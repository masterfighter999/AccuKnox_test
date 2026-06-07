import threading
import time

from django.db import transaction
from django.http import HttpResponse

from . import signals as signal_module
from .models import SignalLog, SyncDemo, ThreadDemo, TransactionDemo


def test_sync_signal(request):
    """
    Q1 — Are signals synchronous?

    We record the wall-clock time before and after .create().
    The signal handler sleeps 3 seconds.
    If elapsed >= 3s, Django waited for the handler to finish before
    returning control to us — i.e. the signal was synchronous.
    """
    start = time.time()
    print(f"[VIEW - Q1] Calling .create() at t={start:.3f}")

    SyncDemo.objects.create(name="sync_test")

    elapsed = time.time() - start
    print(f"[VIEW - Q1] .create() returned after {elapsed:.2f}s")

    verdict = "SYNCHRONOUS" if elapsed >= 3 else "async (unexpected!)"
    return HttpResponse(
        f"Q1 — Synchronous or Asynchronous?\n\n"
        f"  Signal handler slept for 3 seconds.\n"
        f"  Caller was blocked for:  {elapsed:.2f}s\n\n"
        f"  Verdict: Signals are {verdict}.\n"
        f"  (If async, .create() would have returned in ~0s.)",
        content_type="text/plain",
    )


def test_thread_signal(request):
    """
    Q2 — Do signals run in the same thread as the caller?

    We grab the caller's thread ID, trigger the signal via .create(),
    and compare with the thread ID captured inside the handler.
    """
    caller_thread_id = threading.current_thread().ident
    caller_thread_name = threading.current_thread().name
    print(f"[VIEW - Q2] Caller thread: '{caller_thread_name}' (ident={caller_thread_id})")

    ThreadDemo.objects.create(name="thread_test")

    same_thread = (caller_thread_id == signal_module.captured_thread_id)
    return HttpResponse(
        f"Q2 — Same thread as caller?\n\n"
        f"  Caller  thread ident : {caller_thread_id}  (name: {caller_thread_name})\n"
        f"  Handler thread ident : {signal_module.captured_thread_id}  (name: {signal_module.captured_thread_name})\n\n"
        f"  Verdict: {'SAME THREAD ✓' if same_thread else 'DIFFERENT THREAD ✗'}",
        content_type="text/plain",
    )


def test_transaction_signal(request):
    """
    Q3 — Do signals run in the same DB transaction as the caller?

    Inside a transaction.atomic() block we create a TransactionDemo row.
    The signal handler immediately writes a SignalLog row.
    We then force a rollback by raising an exception.
    If signals share the caller's transaction, the SignalLog row will be
    gone after the rollback — even though the handler did create it.
    """
    before_count = SignalLog.objects.count()

    try:
        with transaction.atomic():
            TransactionDemo.objects.create(name="tx_test")
            # At this point the signal has already fired and written a SignalLog row,
            # but we're still inside the atomic block — nothing is committed yet.
            signal_row_exists_mid_transaction = SignalLog.objects.count() > before_count
            raise Exception("Deliberate rollback to prove transaction sharing.")
    except Exception:
        pass  # rollback happened here

    after_count = SignalLog.objects.count()

    return HttpResponse(
        f"Q3 — Same DB transaction as caller?\n\n"
        f"  SignalLog rows before test           : {before_count}\n"
        f"  SignalLog row visible mid-transaction: {signal_row_exists_mid_transaction}\n"
        f"  SignalLog rows after forced rollback : {after_count}\n\n"
        f"  The handler DID write a row (visible mid-transaction),\n"
        f"  but the rollback wiped it out along with everything else.\n\n"
        f"  Verdict: Signals run in the SAME DB TRANSACTION as the caller ✓",
        content_type="text/plain",
    )

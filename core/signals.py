import threading
import time

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import SignalLog, SyncDemo, ThreadDemo, TransactionDemo

# Module-level variable so the view can read the thread ID captured inside the handler.
captured_thread_id = None
captured_thread_name = None


# ---------------------------------------------------------------------------
# Q1 — Proves signals are SYNCHRONOUS
# The handler sleeps for 3 seconds. If the caller (view) blocks for at least
# 3 seconds waiting for .create() to return, the signal is synchronous.
# ---------------------------------------------------------------------------
@receiver(post_save, sender=SyncDemo)
def sync_demo_handler(sender, instance, created, **kwargs):
    if not created:
        return
    print("[SIGNAL - Q1] Handler started. Sleeping for 3 seconds...")
    time.sleep(3)
    print("[SIGNAL - Q1] Handler finished sleeping.")


# ---------------------------------------------------------------------------
# Q2 — Proves signals run in the SAME THREAD as the caller
# We capture threading.current_thread() inside the handler and expose it
# via module-level variables. The view compares its own thread ID to these.
# ---------------------------------------------------------------------------
@receiver(post_save, sender=ThreadDemo)
def thread_demo_handler(sender, instance, created, **kwargs):
    global captured_thread_id, captured_thread_name
    if not created:
        return
    captured_thread_id = threading.current_thread().ident
    captured_thread_name = threading.current_thread().name
    print(f"[SIGNAL - Q2] Running in thread '{captured_thread_name}' (ident={captured_thread_id})")


# ---------------------------------------------------------------------------
# Q3 — Proves signals run in the SAME DATABASE TRANSACTION as the caller
# The handler writes a SignalLog row. If the caller's transaction rolls back,
# this row disappears too — proving it shared the same transaction.
# ---------------------------------------------------------------------------
@receiver(post_save, sender=TransactionDemo)
def transaction_demo_handler(sender, instance, created, **kwargs):
    if not created:
        return
    log = SignalLog.objects.create(
        message=f"Signal fired for TransactionDemo id={instance.id}"
    )
    print(f"[SIGNAL - Q3] Created SignalLog id={log.id} — still inside caller's transaction.")

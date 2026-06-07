from django.contrib import admin
from .models import SignalLog, SyncDemo, ThreadDemo, TransactionDemo

admin.site.register(SyncDemo)
admin.site.register(ThreadDemo)
admin.site.register(TransactionDemo)
admin.site.register(SignalLog)

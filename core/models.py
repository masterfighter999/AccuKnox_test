from django.db import models


class SyncDemo(models.Model):
    """Used to prove signals are synchronous (Q1)."""
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = 'core'


class ThreadDemo(models.Model):
    """Used to prove signals run in the same thread as the caller (Q2)."""
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = 'core'


class TransactionDemo(models.Model):
    """Used to prove signals run in the same DB transaction as the caller (Q3)."""
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = 'core'


class SignalLog(models.Model):
    """A simple log record written by the Q3 signal handler."""
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = 'core'

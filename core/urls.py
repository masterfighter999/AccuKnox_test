from django.urls import path
from . import views

urlpatterns = [
    path('q1-sync/', views.test_sync_signal, name='q1-sync'),
    path('q2-thread/', views.test_thread_signal, name='q2-thread'),
    path('q3-transaction/', views.test_transaction_signal, name='q3-transaction'),
]

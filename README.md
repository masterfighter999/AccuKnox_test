# Django Signals & Custom Classes Demo

This project provides concrete proof for the behavior of Django signals and implements a custom iterable `Rectangle` class in Python.

---

## Part 1: Django Signals Answers

### Question 1: By default, are Django signals executed synchronously or asynchronously?

* **Answer:** Django signals are executed **synchronously** by default.
* **Proof Code:**
  * Signal Handler: [core/signals.py](https://github.com/masterfighter999/AccuKnox_test/blob/main/core/signals.py#L19-L25)
  * Verification View: [core/views.py](https://github.com/masterfighter999/AccuKnox_test/blob/main/core/views.py#L11-L36)

---

### Question 2: Do Django signals run in the same thread as the caller?

* **Answer:** Yes, Django signals run in the **same thread** as the caller.
* **Proof Code:**
  * Signal Handler: [core/signals.py](https://github.com/masterfighter999/AccuKnox_test/blob/main/core/signals.py#L33-L40)
  * Verification View: [core/views.py](https://github.com/masterfighter999/AccuKnox_test/blob/main/core/views.py#L39-L59)

---

### Question 3: By default, do Django signals run in the same database transaction as the caller?

* **Answer:** Yes, Django signals run in the **same database transaction** as the caller.
* **Proof Code:**
  * Signal Handler: [core/signals.py](https://github.com/masterfighter999/AccuKnox_test/blob/main/core/signals.py#L48-L55)
  * Verification View: [core/views.py](https://github.com/masterfighter999/AccuKnox_test/blob/main/core/views.py#L62-L95)

---

## Part 2: Custom Classes in Python

### Rectangle Class

* **Implementation:** [rectangle.py](https://github.com/masterfighter999/AccuKnox_test/blob/main/rectangle.py)

---

## Setup & Running the Tests

1. Run migrations:
   ```bash
   python manage.py makemigrations core
   python manage.py migrate
   ```

2. Start the development server:
   ```bash
   python manage.py runserver
   ```

3. Test URLs:
   - Synchronous Proof: `http://127.0.0.1:8000/signals/q1-sync/`
   - Thread Proof: `http://127.0.0.1:8000/signals/q2-thread/`
   - Transaction Proof: `http://127.0.0.1:8000/signals/q3-transaction/`

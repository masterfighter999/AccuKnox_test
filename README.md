# Django Signals & Custom Classes Demo

This project provides concrete proof for the behavior of Django signals and implements a custom iterable `Rectangle` class in Python.

---

## Part 1: Django Signals Answers

### Question 1: By default, are Django signals executed synchronously or asynchronously?

* **Answer:** Django signals are executed **synchronously** by default.
* **Proof Code:**
  * Signal Handler: [core/signals.py](file:///c:/Users/swaya/Downloads/AccuKnox_test/core/signals.py#L14-L24)
  * Verification View: [core/views.py](file:///c:/Users/swaya/Downloads/AccuKnox_test/core/views.py#L9-L33)

---

### Question 2: Do Django signals run in the same thread as the caller?

* **Answer:** Yes, Django signals run in the **same thread** as the caller.
* **Proof Code:**
  * Signal Handler: [core/signals.py](file:///c:/Users/swaya/Downloads/AccuKnox_test/core/signals.py#L27-L38)
  * Verification View: [core/views.py](file:///c:/Users/swaya/Downloads/AccuKnox_test/core/views.py#L36-L54)

---

### Question 3: By default, do Django signals run in the same database transaction as the caller?

* **Answer:** Yes, Django signals run in the **same database transaction** as the caller.
* **Proof Code:**
  * Signal Handler: [core/signals.py](file:///c:/Users/swaya/Downloads/AccuKnox_test/core/signals.py#L41-L53)
  * Verification View: [core/views.py](file:///c:/Users/swaya/Downloads/AccuKnox_test/core/views.py#L57-L91)

---

## Part 2: Custom Classes in Python

### Rectangle Class

* **Implementation:** [rectangle.py](file:///c:/Users/swaya/Downloads/AccuKnox_test/rectangle.py)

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

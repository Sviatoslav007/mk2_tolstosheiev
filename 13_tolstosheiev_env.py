import os

VARIABLE_NAME = "STUDENT_SURNAME"

surname = os.getenv(VARIABLE_NAME)

if surname:
    print(f"Значення системної змінної {VARIABLE_NAME}: {surname}")
else:
    print(f"Системна змінна {VARIABLE_NAME} відсутня")

import unittest
from contextlib import redirect_stdout
from io import StringIO

from task_manager import task_utils
from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    view_pending_tasks,
)
from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)


class TaskManagerTests(unittest.TestCase):
    def setUp(self):
        task_utils.tasks.clear()

    def test_validators_reject_empty_fields_and_bad_dates(self):
        with self.assertRaisesRegex(ValueError, "Task title"):
            validate_task_title("  ")
        with self.assertRaisesRegex(ValueError, "Task description"):
            validate_task_description("")
        with self.assertRaisesRegex(ValueError, "YYYY-MM-DD"):
            validate_due_date("12/31/2026")
        with self.assertRaisesRegex(ValueError, "YYYY-MM-DD"):
            validate_due_date("2026-1-2")
        with self.assertRaisesRegex(ValueError, "YYYY-MM-DD"):
            validate_due_date("2026-02-30")

        self.assertTrue(validate_task_title("Plan sprint"))
        self.assertTrue(validate_task_description("Prepare tasks"))
        self.assertTrue(validate_due_date("2026-12-31"))

    def test_add_task_stores_dictionary_and_rejects_invalid_input(self):
        task = add_task("  Plan sprint ", " Prepare tasks ", "2026-12-31")

        self.assertEqual(
            task,
            {
                "title": "Plan sprint",
                "description": "Prepare tasks",
                "due_date": "2026-12-31",
                "completed": False,
            },
        )
        with redirect_stdout(StringIO()) as output:
            self.assertIsNone(add_task("", "Description", "2026-12-31"))
        self.assertEqual(
            output.getvalue().count("Task title must be a non-empty string"),
            1,
        )
        self.assertEqual(len(task_utils.tasks), 1)

    def test_completion_and_pending_tasks(self):
        add_task("First", "First details", "2026-12-31")
        add_task("Second", "Second details", "2026-12-31")

        with redirect_stdout(StringIO()):
            self.assertTrue(mark_task_as_complete(0))
            pending = view_pending_tasks()
            self.assertFalse(mark_task_as_complete(10))

        self.assertEqual([task["title"] for task in pending], ["Second"])
        self.assertTrue(task_utils.tasks[0]["completed"])

    def test_progress_handles_empty_and_completed_tasks(self):
        self.assertEqual(calculate_progress(), 0.0)
        add_task("First", "First details", "2026-12-31")
        add_task("Second", "Second details", "2026-12-31")

        with redirect_stdout(StringIO()):
            mark_task_as_complete(0)

        self.assertEqual(calculate_progress(), 50.0)


if __name__ == "__main__":
    unittest.main()
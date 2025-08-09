# TASKS — Happy Path Exploratory Checklist (SimplePractice)

> **Scope:** High-level checklist for happy path scenarios only, based on exploratory testing of the **Tasks** feature at `https://secure.simplepractice.com`.  
> **Approach:** Exploratory testing, broken down into functional sections (e.g., Create, Complete).  
> **Note:** Negative cases, bug filing, or detailed step-by-step instructions are intentionally omitted.

---

## 1) Navigation & Visibility
- [ ] Verify the Tasks section is accessible from the main navigation.
- [ ] Verify the Active Tasks list is displayed by default.
- [ ] Verify the Completed Tasks list is accessible from the Tasks section.

---

## 2) Create Task
- [ ] Verify a task can be created with only a title.
- [ ] Verify a task can be created with a title and due date.
- [ ] Verify a task can be created with notes or description.
- [ ] Verify a task can be created with an associated client.
- [ ] Verify a task can be created with labels/tags.
- [ ] Verify newly created tasks appear in the Active list.
- [ ] After save, the input/compose form resets and is ready for a new task.

---

## 3) View Task Details
- [ ] Verify task details display correctly when opened.
- [ ] Verify closing the detail view returns to the Tasks list without losing state.

---

## 4) Edit Task
- [ ] Verify the task title can be updated successfully.
- [ ] Verify the due date can be updated successfully.
- [ ] Verify notes or description can be updated successfully.
- [ ] Verify client association can be updated successfully.
- [ ] Verify labels/tags can be updated successfully.

---

## 5) Complete Task
- [ ] Verify a task can be completed from the Active list.
- [ ] Verify a completed task appears in the Completed list.
- [ ] Verify completion indicators or timestamps are displayed.

---

## 6) Reopen Task
- [ ] Verify a completed task can be reopened.
- [ ] Verify a reopened task returns to the Active list with original details intact.

---

## 7) Delete Task
- [ ] Verify a task can be deleted successfully from the Active list.
- [ ] Verify a task can be deleted successfully from the Completed list.
- [ ] From detail or list, **delete** a task → success message appears.
- [ ] Deleted task no longer appears in Active or Completed lists.

---

## 8) Sorting & Filtering
- [ ] Verify tasks can be sorted by due date.
- [ ] Verify tasks can be sorted by recently created/updated.
- [ ] Verify tasks can be filtered by client (not supported).
- [ ] Verify tasks can be filtered by label/tag (not supported).
- [ ] Verify the search function returns matching tasks.
- [ ] Clear filters → full Active list returns.
- [ ] Use **search** by keyword → matching tasks (title/notes) are returned; no false positives.

---

## 9) Recurring Tasks (not supported)
- [ ] Verify a recurring task can be created successfully.
- [ ] Verify completing one occurrence of a recurring task schedules the next occurrence.
- [ ] Create a **recurring task** (e.g., daily/weekly) → recurrence indicator appears.
- [ ] Mark one occurrence **complete** → next occurrence is scheduled/visible as expected.
- [ ] Edit recurrence rule (e.g., weekly → monthly) → future occurrences reflect the new rule.

---

## 10) Mobile/Responsive
- [ ] Verify the Tasks feature is functional and accessible on mobile view.
- [ ] On a narrow viewport, **Tasks list** is usable: key actions (create, complete, filter) are accessible.
- [ ] Task detail is readable and editable; controls are not clipped.
- [ ] Completed view remains accessible and functional.

---

## 11) Data Persistence
- [ ] Verify task data persists after page refresh.
- [ ] Verify task data persists after logging out and logging back in.
- [ ] Open Tasks in a new tab/window → same data and filters (if persisted) load correctly.
def clean_database(record_ids):
# Requirement: Remove all odd numbers from the list
 for record_id in record_ids:
  if record_id % 2 != 0:
   record_ids.remove(record_id)
 return record_ids
# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")

def clean_database_new(record_ids):
  return [rid for rid in record_ids if rid % 2 == 0]

cleaned_new = clean_database_new(data)
print(f"New Final List: {cleaned_new}")

"""
I ran the code in VS Code with the debugger.
At the first step, when 1 was removed, the list shifted left and 3 moved into index 0.
The loop pointer moved forward to index 1, so 3 was skipped. Later the same thing happened with 7 and 9.
That is why the wrong final list was printed: [3, 4, 6, 9, 10].

To fix it, I tried two ways:
  1. Loop backwards so removing items does not skip anything.
  2. Make a new list using a list comprehension: [rid for rid in record_ids if rid % 2 == 0].

 After the fix, the debugger showed the list correctly and the terminal printed the right result: [4, 6, 10].
"""

# OOP Data Processing Lab (Commit 3)

## Lab Overview

This lab converts the procedural data-processing code from the previous lab
(Commit 2) into an **object-oriented** design. Instead of loose functions and
global lists, the code is organized into classes:

- `DataLoader` reads a CSV file and turns it into a list of dictionaries.
- `Table` wraps that list and provides the operations we need to analyze it
  (filtering rows and aggregating a column).

The program uses the `Cities.csv` dataset to answer questions such as the
average temperature of all cities, the cities in a given country, and the
number of unique countries.

## Project Structure

```
oop_lab_1/
│
├── README.md             # This file
├── Cities.csv            # The dataset
└── data_processing.py    # The analysis code (DataLoader, Table, and test code)
```

## Design Overview

A row in the data is a dictionary, e.g.
`{'city': 'Augsburg', 'country': 'Germany', 'latitude': '48.35', 'longitude': '10.90', 'temperature': '4.54'}`,
and a table is a list of such dictionaries.

### `DataLoader`

Loads data files from disk.

| Item | Description |
|------|-------------|
| `base_path` (attribute) | Folder where data files are found. Defaults to the folder containing `data_processing.py`. |
| `__init__(base_path=None)` | Sets `base_path`. |
| `load_csv(filename)` | Opens `base_path / filename`, reads it with `csv.DictReader`, and returns a list of dictionaries (one per row). |

### `Table`

Represents one named table and the operations on it.

| Item | Description |
|------|-------------|
| `table_name` (attribute) | Name of the table, e.g. `'cities'`. |
| `table` (attribute) | The rows: a list of dictionaries. |
| `__init__(table_name, table)` | Stores the name and the rows. |
| `filter(condition)` | Takes a function that receives a row and returns `True`/`False`. Returns a **new** `Table` with only the matching rows; the original is unchanged. Because it returns a `Table`, calls can be chained, e.g. `t.filter(...).aggregate(...)`. |
| `aggregate(function, aggregation_key)` | Collects the values of one column into a list and returns `function(values)`. Values that look like numbers are converted to `float`, so `sum`, `max`, etc. work on columns like `temperature`; text values (e.g. `country`) are left as strings. |
| `__len__()` | Number of rows. |
| `__str__()` | Short description of the table (name and row count). |

## How to Test and Run

1. Make sure Python 3 is installed and that `Cities.csv` is in the same folder as `data_processing.py`.
2. From inside the `oop_lab_1` folder, run:

   ```
   python data_processing.py
   ```

3. The test code at the bottom of `data_processing.py` runs automatically and prints:
   - the average temperature of all cities
   - all cities in Germany
   - all cities in Spain with temperature above 12°C
   - the number of unique countries
   - the average temperature of cities in Germany
   - the maximum temperature of cities in Italy

   Compare the output with the expected results from the lab to confirm the implementation is correct.




*****  Note for the Grader (not part of the lab work). ***** 

For the OOP Data Processing lab (Commit 3 and Commit 4), I submitted the link after the 16 Nov 2026 deadline. I talked with the teacher, and they said it was fine because this lab continues from Commit 1 and 2, so all commits are in the same repository:

https://github.com/Prowzaz/data-processing-lab

Commit 3 and Commit 4 were pushed on 16 Nov 2026 Before 13:00 PM. Deadline (you can see the dates in the commit history). Please let me know if you need anything else.

Thank you ...

      Jirapat Taetawan

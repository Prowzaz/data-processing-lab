import csv, os
from pathlib import Path

class DataLoader:
    """Handles loading CSV data files."""

    def __init__(self, base_path=None):
        """Initialize the DataLoader with a base path for data files.
        """
        if base_path is None:
            self.base_path = Path(__file__).parent.resolve()
        else:
            self.base_path = Path(base_path)

    def load_csv(self, filename):
        """Load a CSV file and return its contents as a list of dictionaries.
        """
        filepath = self.base_path / filename
        data = []

        with filepath.open() as f:
            rows = csv.DictReader(f)
            for row in rows:
                data.append(dict(row))

        return data

class DB:
    """A very small database: a collection (list) of Table objects.

    Attributes:
        tables (list[Table]): the tables stored in the database.
    """

    def __init__(self):
        """Create an empty database."""
        self.tables = []

    def insert(self, table):
        """Add a Table to the database."""
        self.tables.append(table)

    def search(self, table_name):
        """Return the table whose table_name matches, or None if not found."""
        for table in self.tables:
            if table.table_name == table_name:
                return table
        return None


class Table:
    """A named table: a list of rows, where each row is a dictionary.

    Attributes:
        table_name (str): name used to identify the table.
        table (list[dict]): the rows of the table.
    """

    def __init__(self, table_name, table):
        """Create a table.

        table_name: the name of the table (e.g. 'cities')
        table: a list of dictionaries, one dictionary per row
        """
        self.table_name = table_name
        self.table = table

    def filter(self, condition):
        """Return a new Table containing only the rows for which
        condition(row) is True. The original table is not changed.
        """
        filtered_table = Table(self.table_name + '_filtered', [])
        for row in self.table:
            if condition(row):
                filtered_table.table.append(row)
        return filtered_table

    def aggregate(self, function, aggregation_key):
        """Apply `function` to the list of values in column `aggregation_key`
        and return the result.

        Values that look like numbers are converted to float so that
        numeric functions (sum, max, ...) work; non-numeric values
        (e.g. country names) are passed through unchanged.
        """
        values = []
        for row in self.table:
            value = row[aggregation_key]
            try:
                value = float(value)
            except ValueError:
                pass
            values.append(value)
        return function(values)

    def join(self, other_table, common_key):
        """Inner-join this table with other_table on common_key.

        Every row of this table is combined with the row(s) of other_table
        that have the same value for common_key. Rows without a match are
        dropped. The columns of this table come first, followed by the
        remaining columns of other_table. Neither original table changes.
        Returns a new Table.
        """
        # Index the other table by key value so each lookup is fast.
        index = {}
        for row in other_table.table:
            index.setdefault(row[common_key], []).append(row)

        joined_table = Table(
            self.table_name + '_' + other_table.table_name + '_joined', [])
        for row in self.table:
            for match in index.get(row[common_key], []):
                merged_row = dict(row)
                merged_row.update(match)
                joined_table.table.append(merged_row)
        return joined_table

    def __len__(self):
        """Number of rows in the table."""
        return len(self.table)

    def __str__(self):
        return self.table_name + ':' + str(self.table)


loader = DataLoader()
cities = loader.load_csv('Cities.csv')
table1 = Table('cities', cities)
countries = loader.load_csv('Countries.csv')
table2 = Table('countries', countries)

my_DB = DB()
my_DB.insert(table1)
my_DB.insert(table2)

my_table1 = my_DB.search('cities')
print("List all cities in Italy:")
my_table1_filtered = my_table1.filter(lambda x: x['country'] == 'Italy')
print(my_table1_filtered)
print()

print("Average temperature for all cities in Italy:")
print(my_table1_filtered.aggregate(lambda x: sum(x)/len(x), 'temperature'))
print()

my_table2 = my_DB.search('countries')
print("List all non-EU countries:")
my_table2_filtered = my_table2.filter(lambda x: x['EU'] == 'no')
print(my_table2_filtered)
print()

print("Number of countries that have coastline:")
print(my_table2.filter(lambda x: x['coastline'] == 'yes').aggregate(lambda x: len(x), 'coastline'))
print()

my_table3 = my_table1.join(my_table2, 'country')
print("First 5 entries of the joined table (cities and countries):")
for item in my_table3.table[:5]:
    print(item)
print()

print("Cities whose temperatures are below 5.0 in non-EU countries:")
my_table3_filtered = my_table3.filter(lambda x: x['EU'] == 'no').filter(lambda x: float(x['temperature']) < 5.0)
print(my_table3_filtered.table)
print()

print("The min and max temperatures for cities in EU countries that do not have coastlines")
my_table3_filtered = my_table3.filter(lambda x: x['EU'] == 'yes').filter(lambda x: x['coastline'] == 'no')
print("Min temp:", my_table3_filtered.aggregate(lambda x: min(x), 'temperature'))
print("Max temp:", my_table3_filtered.aggregate(lambda x: max(x), 'temperature'))
print()
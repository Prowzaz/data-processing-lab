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

    def __len__(self):
        """Number of rows in the table."""
        return len(self.table)

    def __str__(self):
        return f"Table '{self.table_name}' with {len(self.table)} rows"


loader = DataLoader()
cities = loader.load_csv('Cities.csv')
my_table1 = Table('cities', cities)

# Print the average temperature of all the cities
my_value = my_table1.aggregate(lambda x: sum(x)/len(x), 'temperature')
print(my_value)
print()

# Print all cities in Germany
my_cities = my_table1.filter(lambda x: x['country'] == 'Germany')
cities_list = [[city['city'], city['country']] for city in my_cities.table]
print("All the cities in Germany:")
for city in cities_list:
    print(city)
print()

# Print all cities in Spain with a temperature above 12°C
my_cities = my_table1.filter(lambda x: x['country'] == 'Spain' and float(x['temperature']) > 12.0)
cities_list = [[city['city'], city['country'], city['temperature']] for city in my_cities.table]
print("All the cities in Spain with temperature above 12°C:")
for city in cities_list:
    print(city)
print()

# Count the number of unique countries
my_countries = my_table1.aggregate(lambda x: len(set(x)), 'country')
print("The number of unique countries is:")
print(my_countries)
print()

# Print the average temperature for all the cities in Germany
my_value = my_table1.filter(lambda x: x['country'] == 'Germany').aggregate(lambda x: sum(x)/len(x), 'temperature')
print("The average temperature of all the cities in Germany:")
print(my_value)
print()

# Print the max temperature for all the cities in Italy
my_value = my_table1.filter(lambda x: x['country'] == 'Italy').aggregate(lambda x: max(x), 'temperature')
print("The max temperature of all the cities in Italy:")
print(my_value)
print()
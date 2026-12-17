class Exporter:
    registry = {}

    # Automatically register child classes
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Exporter.registry[cls.fmt] = cls

    # Create an exporter based on format
    @classmethod
    def create(cls, fmt):
        if fmt not in cls.registry:
            raise KeyError(f"Unknown format: {fmt}")

        return cls.registry[fmt]()

    def export(self, rows):
        raise NotImplementedError


class CsvExporter(Exporter):
    fmt = "csv"

    def export(self, rows):
        return "\n".join(
            ",".join(map(str, row)) for row in rows
        )


class JsonExporter(Exporter):
    fmt = "json"

    def export(self, rows):
        return str([list(row) for row in rows])


print(sorted(Exporter.registry))

rows = [(1, "Asha"), (2, "Ravi")]

print(Exporter.create("csv").export(rows))
print(Exporter.create("json").export(rows))
from dataclasses import dataclass


@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int
    patch: int

    @classmethod
    def parse(cls, text):
        major, minor, patch = map(int, text.split("."))
        return cls(major, minor, patch)

    def __str__(self):
        return f"{self.major}.{self.minor}.{self.patch}"


releases = [
    Version.parse(t)
    for t in ["1.10.0", "1.9.2", "2.0.0", "1.9.10"]
]

print([str(v) for v in sorted(releases)])
print(max(releases))
print(Version.parse("1.2.3") == Version(1, 2, 3))
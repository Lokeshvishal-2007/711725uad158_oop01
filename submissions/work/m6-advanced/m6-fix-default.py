from dataclasses import dataclass, field


@dataclass
class Cart:
    owner: str
    items: list = field(default_factory=list)


a = Cart("Asha")
b = Cart("Ravi")

a.items.append("pen")

print(a.items)
print(b.items)
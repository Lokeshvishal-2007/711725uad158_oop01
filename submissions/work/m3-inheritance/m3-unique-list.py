class UniqueList(list):

    def append(self, value):
        if value not in self:
            super().append(value)

    def extend(self, values):
        for value in values:
            self.append(value)


tags = UniqueList()
tags.append("python")
tags.append("oop")
tags.append("python")
tags.extend(["oop", "classes"])

print(tags)
print(len(tags))
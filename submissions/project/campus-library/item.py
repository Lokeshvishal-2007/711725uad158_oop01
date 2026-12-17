from abc import ABC, abstractmethod


class Item(ABC):
    def __init__(self, title, author):
        pass   # store title and author

    # two abstract methods: describe and loan_days

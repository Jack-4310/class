class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"Brand: {self.brand}, Model: {self.model}"


class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)
        self.__storage = storage
        self.battery = battery

    def device_info(self):
        return f"{self.brand} {self.model} with {self.__storage}GB storage, Battery: {self.battery}mAh"

    def charge(self, amount):
        self.battery += amount
        return f"Battery charged. Current battery: {self.battery}mAh"

    def get_storage(self):
        return self.__storage


class Book(Device):
    def __init__(self, title, author, pages):
        super().__init__("Book", title)
        self.author = author
        self.pages = pages

    def device_info(self):
        return f"Book: '{self.model}' by {self.author}, {self.pages} pages"


phone = Smartphone("Samsung", "Galaxy S23", 256, 4500)
book = Book("1984", "George Orwell", 328)

print(phone.device_info())
print(phone.charge(500))
print("Storage:", phone.get_storage())
print(book.device_info())

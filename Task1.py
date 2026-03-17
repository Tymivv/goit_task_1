from abc import ABC, abstractmethod
from datetime import datetime


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if not value.isdigit():
            raise ValueError("Телефон має містити тільки цифри")
        super().__init__(value)


class Birthday(Field):
    def __init__(self, value):
        try:
            datetime.strptime(value, "%d.%m.%Y")
        except ValueError:
            raise ValueError("Невірний формат дати. Використовуйте DD.MM.YYYY")
        super().__init__(value)


class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone: str):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str):
        self.phones = [p for p in self.phones if p.value != phone]

    def edit_phone(self, old_phone: str, new_phone: str):
        for p in self.phones:
            if p.value == old_phone:
                p.value = new_phone
                return
        raise ValueError("Телефон не знайдено")

    def add_birthday(self, birthday: str):
        self.birthday = Birthday(birthday)

    def __str__(self):
        phones = ", ".join(p.value for p in self.phones)
        bday = self.birthday.value if self.birthday else "немає"
        return f"{self.name.value}: {phones} | ДН: {bday}"


class AddressBook:
    def __init__(self):
        self.records = {}

    def add_record(self, record: Record):
        self.records[record.name.value] = record

    def find(self, name: str):
        return self.records.get(name)

    def delete(self, name: str):
        if name in self.records:
            del self.records[name]

    def get_all(self):
        return list(self.records.values())


class BaseView(ABC):
    @abstractmethod
    def show_contacts(self, contacts):
        pass

    @abstractmethod
    def show_message(self, message: str):
        pass

    @abstractmethod
    def show_help(self):
        pass


class ConsoleView(BaseView):
    def show_contacts(self, contacts):
        if not contacts:
            print("Немає контактів")
            return

        for record in contacts:
            print(record)

    def show_message(self, message: str):
        print(message)

    def show_help(self):
        print("\nДоступні команди:")
        print("add <ім'я> <телефон>")
        print("change <ім'я> <старий> <новий>")
        print("phone <ім'я>")
        print("all")
        print("add-birthday <ім'я> <дата DD.MM.YYYY>")
        print("exit\n")


def parse_input(user_input):
    parts = user_input.strip().split()
    command = parts[0].lower()
    args = parts[1:]
    return command, args


def main():
    book = AddressBook()
    view = ConsoleView()

    view.show_message("Вітаю! Я ваш бот-помічник")
    view.show_help()

    while True:
        user_input = input(">>> ")
        command, args = parse_input(user_input)

        try:
            if command == "add":
                name, phone = args
                record = book.find(name)

                if record:
                    record.add_phone(phone)
                else:
                    record = Record(name)
                    record.add_phone(phone)
                    book.add_record(record)

                view.show_message("Контакт додано")

            elif command == "change":
                name, old_phone, new_phone = args
                record = book.find(name)

                if not record:
                    view.show_message("Контакт не знайдено")
                else:
                    record.edit_phone(old_phone, new_phone)
                    view.show_message("Телефон оновлено")

            elif command == "phone":
                name = args[0]
                record = book.find(name)

                if not record:
                    view.show_message("Контакт не знайдено")
                else:
                    view.show_message(str(record))

            elif command == "all":
                view.show_contacts(book.get_all())

            elif command == "add-birthday":
                name, birthday = args
                record = book.find(name)

                if not record:
                    view.show_message("Контакт не знайдено")
                else:
                    record.add_birthday(birthday)
                    view.show_message("День народження додано")

            elif command == "help":
                view.show_help()

            elif command in ["exit", "close"]:
                view.show_message("До побачення!")
                break

            else:
                view.show_message("Невідома команда")

        except ValueError as e:
            view.show_message(str(e))
        except Exception:
            view.show_message("Помилка введення команди")


if __name__ == "__main__":
    main()

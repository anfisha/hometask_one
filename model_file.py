from my_exception import IDError
class PhoneBook:
    key_contact = [
        'name',
        'phone',
        'comment'
    ]

    SEPARATOR = ';'
    def __init__(self, path: str):
        self.phonebook = {}
        self.path = path


    def _next_id(self):
        if self.phonebook:
            return max(self.phonebook) + 1
        return 1

    def _new_contact(self, data: list[str]) -> dict[str, str]:
        return {self.key_contact[i]: data[i] for i in range(len(self.key_contact))}

    def open_file(self):
        with open(self.path, 'r', encoding='UTF-8') as file:
            for idx, line in enumerate(file.readlines(), 1):
                contact_data = line.strip().split(self.SEPARATOR)
                contact = self._new_contact(contact_data)
                self.phonebook[idx] = contact


    def save_file(self):
        contacts = [self.SEPARATOR.join(list(i.values())) for i in self.phonebook.values()]
        with open(self.path, 'w', encoding='UTF-8') as file:
            file.write('\n'.join(contacts))

    def add_contact(self, contact:list[str]):
        self.phonebook[self._next_id()] = self._new_contact(contact)
        return contact[0]

    def find_contact(self, keyw: str) -> dict[int, dict[str, str]]:
        result = {}
        for idx, contact in self.phonebook.items():
            for entry in contact.values():
                if keyw.lower() in entry.lower():
                    result[idx] = contact
                    break
        return result

    def edit_contact(self, id_contact: str, new_data_contact:list[str]) -> str:
        if int(id_contact) in self.phonebook:
            contact = self.phonebook[int(id_contact)]
            new_data_contact = self._new_contact(new_data_contact)
            for key in self.key_contact:
                if new_data_contact[key]:
                    contact[key] = new_data_contact[key]
            self.phonebook[int(id_contact)] = contact
            return contact['name']
        raise IDError

    def delete_contact(self,contact_id: str) -> str:
        if int(contact_id) in self.phonebook:
            contact = self.phonebook.pop(int(contact_id))
            return contact['name']
        raise IDError(contact_id)

class Customer:
    def __init__(self, first_name, family_name, age):
        self.first_name = first_name
        self.family_name = family_name
        self.age = age

    # C-1 フルネームを取得
    def full_name(self):
        return f"{self.first_name} {self.family_name}"

    # C-3 年齢に応じた入場料を計算
    def entry_fee(self):
        if self.age < 20:
            return 1000
        elif self.age < 65:
            return 1500
        else:
            return 1200

    # C-4 顧客情報をCSV形式で取得
    def info_csv(self):
        return str(self.full_name()) + "," + str(self.age) + "," + str(self.entry_fee())


if __name__ == "__main__":
    ken = Customer(first_name="Ken", family_name="Tanaka", age=15)
    tom = Customer(first_name="Tom", family_name="Ford", age=57)
    ieyasu = Customer(first_name="Ieyasu", family_name="Tokugawa", age=75)

    # C-1
    print(ken.full_name())  # Ken Tanaka
    print(tom.full_name())  # Tom Ford
    print(ieyasu.full_name())  # Ieyasu Tokugawa

    # C-2
    print(ken.age)  # 15
    print(tom.age)  # 57
    print(ieyasu.age)  # 75

    # C-3
    print(ken.entry_fee())  # 1000
    print(tom.entry_fee())  # 1500
    print(ieyasu.entry_fee())  # 1200

    # C-4
    print(ken.info_csv())  # Ken Tanaka,15,1000
    print(tom.info_csv())  # Tom Ford,57,1500
    print(ieyasu.info_csv())  # Ieyasu Tokugawa,75,1200

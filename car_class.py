class Car:

    colour = "mavi"
    model = "bmv"
    year = 2005

    def drive(self):
        print("araba sürülüyor")

    def stop(self):
        print("araba durduluyor")

    def info(self):
        print(f"arabanın rengi: {self.colour}, modeli: {self.model}, üretim yılı: {self.year}")

car1 = Car()
car1.info()
car1.drive()
a = car1
print (car1)

car2 = Car()
car2.colour = "sarı"
car2.model = "audi"
car2.year = "2025"
car2.info()
car2.drive()
b = car2

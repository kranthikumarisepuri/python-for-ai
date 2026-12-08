print("Hello World!")

import requests

# Download a web page
response = requests.get("https://api.github.com")

print(response.status_code)  # Should print 200


name = "Alice"

age = 25
temp = -5.5

name = "Dave"

a = 5 / 5
print(a)

power = 10**2
print(power)

string = "my name is k"

my_lond_string = """
frist name is k
last name is s
"""

print(my_lond_string)

f_name = "k"
l_name = "s"
full_name = f_name + " " + l_name
print(full_name)

long_dash = "-" * 4

print(full_name)
print(long_dash)

len(full_name)

age = 16

can_vote = age >= 18

age = 25
has_license = True

can_drive = age >= 16 and has_license
print(can_drive)

score = 10
score = score + 5

score = 10
score += 5

print(score)

name = "kranthi"
string = f"my name is {name}"
print(string)

name = "Dave"

name.upper()

name.lower()

sentence = "My name is Dave"
sentence.title()

temp = 31

if temp > 30:
    print("Its too hot!")
elif temp > 25:
    print("Its hot!")
else:
    print("Its nice weather")


for i in range(5):
    print(i)


for i in range(5):
    print("hello world")

for i in range(1, 7):
    print(i)

for i in range(1, 10, 2):
    print(i)


age = 25
has_license = False

my_list = ["Alice", 25, age, True, has_license]
print(my_list)

name = my_list[0]
age = my_list[1]

has_license = my_list[0]
print(has_license)

print(my_list[0:3])
print(my_list[1:])

my_list[0] = "Dave"
my_list.append("Alice")
my_list.remove("Alice")

my_list.insert(1, "Alice")
last = my_list.pop()

del my_list[0]

num = [1, 3, 4, 1, 5, 9]

num.count(1)
print(num.index(4))
num.sort()
print(num)
new_list = num.copy()
print(new_list)

fruits = ["apple", "banana", "mango"]
if "apple" in fruits:
    print("found apple")

if fruits:
    print("list has items")
else:
    print("list is empty")


person = {"name": "Alice", "age": 25, "city": "NY"}

print(person)

person["name"] = "Dave"
person["license"] = True

del person["license"]

empty = ()
point = (3, 5)
colors = ("red", "green", "blue")

# colors[1] = "brown"

print(colors[0:2])

empty_set = set()

fruits = set(["apple", "banana", "orange"])

scores = [80, 90, 92, 80, 90]
unique_score = set(scores)


def greet():
    print("Hello!")
    print("Hello again!")


greet()


def check_weather():
    temp = 30
    if temp > 25:
        print("its hot")
    else:
        print("its nice weather")


check_weather()


def greet(name):
    print(f"Hello, {name}")


greet(name="Alice")

greet("Dave")


def greet(fname="kranthi", lname="sepuri"):
    print(f"Hello, {fname} {lname}")


greet("kumari", "asdf")


def cal_total(price, tax_rate, discount):
    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"total ${final_price}")


cal_total(100, 0.08, 10)


def add_return(a, b):
    return a + b


result = add_return(5, 10)
print(result)


def simple_func():
    num = [1, 2, 3, 4, 5]
    f_num = num[0]
    l_num = num[-1]
    return f_num, l_num


f_num, l_num = simple_func()

import math

math.sqrt(9)

from math import sqrt, pi

a = pi * 1
print(a)

import random

number = random.randint(1, 10)
choice = random.choice(["apple", "banana", "orange"])

import datetime

today = datetime.date.today()
print(today)

import os

current_dir = os.getcwd()
print(current_dir)

import requests

# We need coordinates to get weather data
latitude = 48.85  # Paris latitude
longitude = 2.35  # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data)

temp = data["current"]["temperature_2m"]

import requests


def get_weather(latitude, longitude):
    response = requests.get(
        f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m"
    )
    data = response.json()
    return data["current"]["temperature_2m"]


# Get temperature for different cities
paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Paris: {paris_temp}°C")
print(f"London: {london_temp}°C")
print(f"Tokyo: {tokyo_temp}°C")


# ================errors========
x = 2

if x > 5:  # SyntaxError
    print("Big number")


# Division by zero
# result = 10 / 0  # ZeroDivisionError

score = 4
# Variable doesn't exist
print(score)  # NameError

# Wrong type
# "hello" + 5  # TypeError

try:
    result = 10 / 0
except:
    print("hiii")


try:
    # Read a number from a file
    with open("number.txt", "r") as f:
        text = f.read()
    number = int(text)
    result = 100 / number
    print(f"Result: {result}")
except FileNotFoundError:
    print("Could not find number.txt")
except ValueError:
    print("File doesn't contain a valid number")
except ZeroDivisionError:
    print("Cannot divide by zero")

# =========class===================


class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed


class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color


Dog1 = Dog(name="Jerry", breed="Lab")

Dog1.name

x = [1, 2, 3]
y = x
y.append(4)
print(x)

# ===========================


class APIConfig:
    def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"


# Create different configurations
# Using positional for required arg, named for optional
dev_config = APIConfig("sk-dev-key", max_tokens=50)

# Using all named arguments (clearest)
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

# Access the configuration
print(dev_config.model)  # gpt-3.5-turbo
print(prod_config.model)  # gpt-4
print(prod_config.max_tokens)  # 1000

# =======================================


class DataValidator:
    def __init__(self):
        self.errors = []

    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        return True

    def validate_age(self, age):
        if age < 0 or age > 150:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True

    def get_errors(self):
        return self.errors


# Use the validator
validator = DataValidator()

# Notice: we don't pass self, just the email
validator.validate_email(email="bad-email")
validator.validate_age(age=200)

# Or using positional arguments
validator.validate_email("another-bad-email")
validator.validate_age(150)

print(validator.get_errors())
# ['Invalid email: bad-email', 'Invalid age: 200', 'Invalid email: another-bad-email']

# ============inheritance==================


class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

    def sleep(self):
        return f"{self.name} is sleeping"


class Dog(Animal):
    def bark(self):
        return f"{self.name} says woof!"


Dog1 = Dog(name="Max")

print(Dog1.eat())
print(Dog1.sleep())
print(Dog1.bark())


class Animal:
    def __init__(self, name):
        self.name = name
        self.is_pet = True


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Pass name to parent's __init__
        self.breed = breed  # Dog-specific attribute

    def describe(self):
        return f"{self.name} is a {self.breed}"


# Create dogs with breeds - positional arguments
golden = Dog("Buddy", "Golden Retriever")

# Or with named arguments (clearer)
poodle = Dog(name="Max", breed="Poodle")

print(golden.describe())  # Buddy is a Golden Retriever
print(golden.is_pet)  # True (inherited from Animal)


class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        return f"{self.name} makes a sound"


class Dog(Animal):
    def make_sound(self):  # Override parent method
        return f"{self.name} barks: Woof!"


class Cat(Animal):
    def make_sound(self):  # Override parent method
        return f"{self.name} meows: Meow!"


# Different animals, different sounds
generic = Animal(name="Something")
dog = Dog(name="Buddy")
cat = Cat(name="Whiskers")

print(generic.make_sound())  # Something makes a sound
print(dog.make_sound())  # Buddy barks: Woof!
print(cat.make_sound())  # Whiskers meows: Meow!

# ======================================

import os

# Read from environment
api_key = os.environ.get("API_KEY")
database = os.environ.get("DATABASE_NAME", "default.db")

print(f"Using database: {database}")
print(f"Using api_key: {api_key}")

# ================================

from dotenv import load_dotenv
import os

# Load the .env file
load_dotenv()

# Now use your variables
api_key = os.environ.get("API_KEY")
debug = os.environ.get("DEBUG")
database = os.environ.get("DATABASE_URL")

print(f"API Key: {api_key}")
print(f"Database URL: {database}")
print(f"Debug mode: {debug}")

# ================================

import os


def calculate_total(items):
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return total


shopping_cart = [
    {"name": "apple", "price": 0.5, "quantity": 6},
    {"name": "banana", "price": 0.3, "quantity": 8},
]
print(calculate_total(shopping_cart))

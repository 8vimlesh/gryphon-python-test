class Age:
    def check_age(self, age):
        try:
            age = int(age)

            if age < 0:
                print("Age cannot be negative.")
            elif age < 18:
                print("You are a minor.")
            elif age > 100:
                print("Age is too high.")
            else:
                print("You are an adult.")

        except ValueError:
            print("Please enter a valid age.")


# Create object
a = Age()

# Test
a.check_age(15)
a.check_age(25)

a.check_age(-5)

a.check_age("abc")
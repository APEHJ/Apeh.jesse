# physics_calculator.py

def calc_speed():
    print("\n--- Speed Formula: v = d / t ---")
    d = float(input("Enter distance (meters): "))
    t = float(input("Enter time (seconds): "))
    if t == 0:
        print("Time cannot be zero.")
    else:
        v = d / t
        print(f"Speed = {v} m/s")

def calc_work():
    print("\n--- Work Formula: W = F * d ---")
    f = float(input("Enter force (Newtons): "))
    d = float(input("Enter distance (meters): "))
    w = f * d
    print(f"Work = {w} Joules")

def calc_force():
    print("\n--- Force Formula: F = m * a ---")
    m = float(input("Enter mass (kg): "))
    a = float(input("Enter acceleration (m/s^2): "))
    f = m * a
    print(f"Force = {f} Newtons")

def calc_ohms_law():
    print("\n--- Ohm's Law: V = I * R ---")
    i = float(input("Enter current (Amperes): "))
    r = float(input("Enter resistance (Ohms): "))
    v = i * r
    print(f"Voltage = {v} Volts")

def calc_potential_energy():
    print("\n--- Potential Energy: PE = m * g * h ---")
    m = float(input("Enter mass (kg): "))
    h = float(input("Enter height (meters): "))
    g = 9.8  # gravitational constant
    pe = m * g * h
    print(f"Potential Energy = {pe} Joules")


def main():
    while True:
        print("\n=== Physics Formula Calculator ===")
        print("1. Speed (v = d / t)")
        print("2. Work (W = F * d)")
        print("3. Force (F = m * a)")
        print("4. Ohm's Law (V = I * R)")
        print("5. Potential Energy (PE = m * g * h)")
        print("6. Exit")

        choice = input("Choose a formula (1-6): ")

        if choice == "1":
            calc_speed()
        elif choice == "2":
            calc_work()
        elif choice == "3":
            calc_force()
        elif choice == "4":
            calc_ohms_law()
        elif choice == "5":
            calc_potential_energy()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

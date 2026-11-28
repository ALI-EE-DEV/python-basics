# Home Electricity Bill & Load Estimator
print("==========================================")
print("⚡ Home Electricity Bill Calculator ⚡")
print("==========================================")

# 1. User se appliance ki details lena
appliance = input("Appliance ka naam likhein (e.g., Fan, AC, LED): ")
watts = float(input("Power rating kitni hai (Watts mein)? "))
hours = float(input("Rozana kitne ghante chalta hai? "))
unit_price = float(input("Bijli ke 1 Unit (kWh) ki qeemat kya hai (Rs)? "))

# 2. Daily aur Monthly Units (kWh) calculate karna
# Formula: Units (kWh) = (Watts * Hours) / 1000
daily_units = (watts * hours) / 1000
monthly_units = daily_units * 30
monthly_bill = monthly_units * unit_price

# 3. Result display karna
print("\n--- Monthly Report ---")
print(f"Appliance: {appliance}")
print(f"Daily Units: {daily_units:.2f} kWh")
print(f"Monthly Units (30 days): {monthly_units:.2f} kWh")
print(f"Estimated Monthly Bill: Rs. {monthly_bill:.2f}")

# 4. Smart Energy Tip (Simple if-else)
if monthly_units > 100:
    print("⚠️ Tip: Yeh appliance zyada bijli kharch kar raha hai!")
else:
    print("✅ Tip: Bijli ka kharch normal range mein hai.")

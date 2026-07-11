import ahk
try:
    ahk.AHK.click(100, 100)
    print("Success using class method")
except Exception as e:
    print(f"Class method error: {e}")

try:
    a = ahk.AHK(version='v2')
    a.click(100, 100)
    print("Success using instance method")
except Exception as e:
    print(f"Instance method error: {e}")

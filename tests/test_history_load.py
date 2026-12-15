from backend import filesystem as fs

print("\n========== HISTORY LOAD TEST ==========\n")

ok, msg = fs.load_file_system()
print("TEST 1 - Load:", ok, msg)

print("\nMovement history:")
for entry in fs.get_movement_history():
    print(entry)

print("\nRecovery history:")
for entry in fs.get_recovery_history():
    print(entry)

print("\nMovement entries:", len(fs.movement_history))
print("Recovery entries:", len(fs.recovery_history))

print("\n========== TEST COMPLETED ==========")
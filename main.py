print("Welcome to Gym Tracker")

print("1. Add Workout")
print("2. View Workouts")
print("3. Exit")

choice = input("Choose an option:")

if choice == "1":
    exercise = input("Exercise name: ")
    weight = input("Weight: ")
    reps = input("Reps: ")
    
    print("Workout saved!")
    print(exercise, "_",weight,"lbs-",reps,"reps")
    
elif choice == "2":
     print("No workouts yet.")

elif choice == "3":
    print("Goodbye!")
            
else:
     print("Invalid option")
                
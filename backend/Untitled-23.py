class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.is_inside = False

class SwimmingPool:
    def __init__(self):
        self.members = {}
        self.rate_per_hour = 5  # fee per hour
        self.active_sessions = {}

    def register_member(self):
        member_id = input("Enter Member ID: ")
        name = input("Enter Name: ")
        
        if member_id in self.members:
            print("Member already exists!")
        else:
            self.members[member_id] = Member(member_id, name)
            print("Member registered successfully!")

    def check_in(self):
        import time
        member_id = input("Enter Member ID: ")
        
        if member_id in self.members:
            if self.members[member_id].is_inside:
                print("Member already inside!")
            else:
                self.members[member_id].is_inside = True
                self.active_sessions[member_id] = time.time()
                print(f"{self.members[member_id].name} checked in.")
        else:
            print("Member not found!")

    def check_out(self):
        import time
        member_id = input("Enter Member ID: ")
        
        if member_id in self.members and self.members[member_id].is_inside:
            check_in_time = self.active_sessions.pop(member_id)
            duration = (time.time() - check_in_time) / 3600  # hours
            fee = duration * self.rate_per_hour
            
            self.members[member_id].is_inside = False
            
            print(f"{self.members[member_id].name} checked out.")
            print(f"Duration: {duration:.2f} hours")
            print(f"Fee: ${fee:.2f}")
        else:
            print("Member not inside or not found!")

    def show_members(self):
        if not self.members:
            print("No members registered.")
        else:
            for m in self.members.values():
                status = "Inside" if m.is_inside else "Outside"
                print(f"ID: {m.member_id}, Name: {m.name}, Status: {status}")


def main():
    pool = SwimmingPool()
    
    while True:
        print("\n--- Swimming Pool Management ---")
        print("1. Register Member")
        print("2. Check In")
        print("3. Check Out")
        print("4. Show Members")
        print("5. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            pool.register_member()
        elif choice == "2":
            pool.check_in()
        elif choice == "3":
            pool.check_out()
        elif choice == "4":
            pool.show_members()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
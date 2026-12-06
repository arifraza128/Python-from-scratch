

from abc import ABC, abstractmethod


# Abstraction
class CloudResource(ABC):

    def __init__(self, resource_id, name, region):
        self.resource_id = resource_id
        self.name = name
        self.region = region
        self._status = "Stopped"

    @abstractmethod
    def calculate_cost(self):
        pass

    def start(self):
        self._status = "Running"
        print(f"{self.name} started successfully.")

    def stop(self):
        self._status = "Stopped"
        print(f"{self.name} stopped successfully.")

    def get_details(self):
        print("\nResource Details")
        print("----------------")
        print(f"ID: {self.resource_id}")
        print(f"Name: {self.name}")
        print(f"Region: {self.region}")
        print(f"Status: {self._status}")
        print(f"Monthly Cost: ₹{self.calculate_cost()}")


# Inheritance
class VirtualMachine(CloudResource):

    def __init__(self, resource_id, name, region, cpu, ram):
        super().__init__(resource_id, name, region)
        self.cpu = cpu
        self.ram = ram

    # Polymorphism
    def calculate_cost(self):
        return self.cpu * 500 + self.ram * 100

    def get_details(self):
        super().get_details()
        print(f"CPU: {self.cpu} cores")
        print(f"RAM: {self.ram} GB")


class Storage(CloudResource):

    def __init__(self, resource_id, name, region, storage_gb):
        super().__init__(resource_id, name, region)
        self.storage_gb = storage_gb

    def calculate_cost(self):
        return self.storage_gb * 2

    def get_details(self):
        super().get_details()
        print(f"Storage: {self.storage_gb} GB")


# Resource manager
class CloudManager:

    def __init__(self):
        self.resources = {}

    def add_resource(self, resource):
        self.resources[resource.resource_id] = resource
        print("Resource added successfully.")

    def view_resources(self):
        if not self.resources:
            print("No resources available.")
            return

        for resource in self.resources.values():
            resource.get_details()

    def start_resource(self, resource_id):
        resource = self.resources.get(resource_id)

        if resource:
            resource.start()
        else:
            print("Resource not found.")

    def stop_resource(self, resource_id):
        resource = self.resources.get(resource_id)

        if resource:
            resource.stop()
        else:
            print("Resource not found.")

    def delete_resource(self, resource_id):
        if resource_id in self.resources:
            del self.resources[resource_id]
            print("Resource deleted successfully.")
        else:
            print("Resource not found.")

    def total_cost(self):
        total = sum(
            resource.calculate_cost()
            for resource in self.resources.values()
        )

        print(f"Total Monthly Cost: ₹{total}")


# Main program
def main():

    manager = CloudManager()

    while True:
        print("\n===== CLOUD RESOURCE MANAGER =====")
        print("1. Add Virtual Machine")
        print("2. Add Storage")
        print("3. View Resources")
        print("4. Start Resource")
        print("5. Stop Resource")
        print("6. Delete Resource")
        print("7. Calculate Total Cost")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            resource_id = input("Resource ID: ")
            name = input("VM Name: ")
            region = input("Region: ")
            cpu = int(input("CPU Cores: "))
            ram = int(input("RAM (GB): "))

            vm = VirtualMachine(
                resource_id, name, region, cpu, ram
            )

            manager.add_resource(vm)

        elif choice == "2":
            resource_id = input("Resource ID: ")
            name = input("Storage Name: ")
            region = input("Region: ")
            storage_gb = int(input("Storage (GB): "))

            storage = Storage(
                resource_id, name, region, storage_gb
            )

            manager.add_resource(storage)

        elif choice == "3":
            manager.view_resources()

        elif choice == "4":
            resource_id = input("Enter Resource ID: ")
            manager.start_resource(resource_id)

        elif choice == "5":
            resource_id = input("Enter Resource ID: ")
            manager.stop_resource(resource_id)

        elif choice == "6":
            resource_id = input("Enter Resource ID: ")
            manager.delete_resource(resource_id)

        elif choice == "7":
            manager.total_cost()

        elif choice == "8":
            print("Exiting Cloud Resource Manager.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

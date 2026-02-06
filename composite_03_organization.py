"""
Composite Pattern - Organization Example: Company Org Chart

This example demonstrates the Composite pattern in representing a company
organizational hierarchy where individual employees and entire departments
can be treated uniformly. This is a classic use case for the Composite pattern.

Key Concepts:
- Employees are leaves (individual contributors with no reports)
- Departments/Managers are composites (have direct reports)
- All support common operations: get salary, get headcount, display hierarchy
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from enum import Enum


class EmployeeType(Enum):
    """Types of employees in the organization."""
    INDIVIDUAL_CONTRIBUTOR = "IC"
    MANAGER = "Manager"
    DIRECTOR = "Director"
    VP = "VP"
    CEO = "CEO"


# Component - Abstract base for all organization members
class OrganizationComponent(ABC):
    """
    Abstract component representing any member of the organization.
    Both individual employees and departments implement this interface.
    """

    def __init__(self, name: str, title: str, salary: float):
        self.name = name
        self.title = title
        self.salary = salary

    @abstractmethod
    def get_total_salary(self) -> float:
        """Calculate total salary including all subordinates."""
        pass

    @abstractmethod
    def get_headcount(self) -> int:
        """Get total number of people including subordinates."""
        pass

    @abstractmethod
    def display(self, indent: int = 0) -> None:
        """Display the organization structure."""
        pass

    @abstractmethod
    def find_by_name(self, name: str) -> Optional['OrganizationComponent']:
        """Find an employee by name in the hierarchy."""
        pass

    @abstractmethod
    def get_all_employees(self) -> List['OrganizationComponent']:
        """Get a flat list of all employees."""
        pass

    # Default implementations for composite operations
    def add_report(self, employee: 'OrganizationComponent') -> None:
        raise NotImplementedError("Cannot add reports to an individual contributor")

    def remove_report(self, employee: 'OrganizationComponent') -> None:
        raise NotImplementedError("Cannot remove reports from an individual contributor")

    def get_direct_reports(self) -> List['OrganizationComponent']:
        raise NotImplementedError("Individual contributors have no direct reports")


# Leaf - Individual Contributor
class Employee(OrganizationComponent):
    """
    Leaf class representing an individual contributor.
    Employees don't manage anyone and represent the end of the hierarchy.
    """

    def __init__(self, name: str, title: str, salary: float,
                 department: str, skills: List[str] = None):
        super().__init__(name, title, salary)
        self.department = department
        self.skills = skills or []
        self.employee_type = EmployeeType.INDIVIDUAL_CONTRIBUTOR

    def get_total_salary(self) -> float:
        """Individual contributor's salary is just their own salary."""
        return self.salary

    def get_headcount(self) -> int:
        """Individual contributor counts as 1 person."""
        return 1

    def display(self, indent: int = 0) -> None:
        """Display employee information."""
        prefix = "  " * indent
        skills_str = ", ".join(self.skills) if self.skills else "N/A"
        print(f"{prefix}👤 {self.name} - {self.title} (${self.salary:,.0f})")
        print(f"{prefix}   Department: {self.department}, Skills: {skills_str}")

    def find_by_name(self, name: str) -> Optional[OrganizationComponent]:
        """Check if this employee matches the search name."""
        if self.name.lower() == name.lower():
            return self
        return None

    def get_all_employees(self) -> List[OrganizationComponent]:
        """Return just this employee."""
        return [self]


# Composite - Manager/Department
class Manager(OrganizationComponent):
    """
    Composite class representing a manager or department head.
    Managers can have direct reports (both employees and other managers).
    """

    def __init__(self, name: str, title: str, salary: float,
                 department: str, employee_type: EmployeeType = EmployeeType.MANAGER):
        super().__init__(name, title, salary)
        self.department = department
        self.employee_type = employee_type
        self._direct_reports: List[OrganizationComponent] = []

    def add_report(self, employee: OrganizationComponent) -> None:
        """Add a direct report to this manager."""
        self._direct_reports.append(employee)

    def remove_report(self, employee: OrganizationComponent) -> None:
        """Remove a direct report from this manager."""
        self._direct_reports.remove(employee)

    def get_direct_reports(self) -> List[OrganizationComponent]:
        """Get all direct reports."""
        return self._direct_reports.copy()

    def get_total_salary(self) -> float:
        """
        Calculate total salary including all subordinates recursively.
        This is a key benefit of the Composite pattern.
        """
        total = self.salary
        for report in self._direct_reports:
            total += report.get_total_salary()
        return total

    def get_headcount(self) -> int:
        """
        Calculate total headcount including all subordinates recursively.
        """
        count = 1  # Count self
        for report in self._direct_reports:
            count += report.get_headcount()
        return count

    def display(self, indent: int = 0) -> None:
        """
        Display the organizational hierarchy recursively.
        This demonstrates tree traversal.
        """
        prefix = "  " * indent
        icon = "👔" if self.employee_type == EmployeeType.MANAGER else "⭐"
        print(f"{prefix}{icon} {self.name} - {self.title} (${self.salary:,.0f})")
        print(f"{prefix}   Department: {self.department}, "
              f"Reports: {len(self._direct_reports)}, "
              f"Total Headcount: {self.get_headcount()}")

        # Display all direct reports
        for report in self._direct_reports:
            report.display(indent + 1)

    def find_by_name(self, name: str) -> Optional[OrganizationComponent]:
        """
        Search recursively through the hierarchy for an employee by name.
        """
        # Check if this manager matches
        if self.name.lower() == name.lower():
            return self

        # Search all direct reports recursively
        for report in self._direct_reports:
            result = report.find_by_name(name)
            if result:
                return result

        return None

    def get_all_employees(self) -> List[OrganizationComponent]:
        """
        Get a flat list of all employees in this hierarchy.
        Recursive aggregation operation.
        """
        employees = [self]
        for report in self._direct_reports:
            employees.extend(report.get_all_employees())
        return employees

    def get_managers(self) -> List['Manager']:
        """Get all managers in this hierarchy."""
        managers = [self]
        for report in self._direct_reports:
            if isinstance(report, Manager):
                managers.extend(report.get_managers())
        return managers

    def get_department_breakdown(self) -> dict:
        """Get headcount by department."""
        breakdown = {}
        for employee in self.get_all_employees():
            dept = employee.department
            breakdown[dept] = breakdown.get(dept, 0) + 1
        return breakdown


def demonstrate_basic_hierarchy():
    """Demonstrate a simple organizational hierarchy."""
    print("=" * 70)
    print("BASIC ORGANIZATIONAL HIERARCHY")
    print("=" * 70)

    # Create a simple team
    manager = Manager("Alice Johnson", "Engineering Manager", 120000, "Engineering")

    # Add individual contributors
    dev1 = Employee("Bob Smith", "Senior Developer", 95000, "Engineering",
                    ["Python", "JavaScript", "AWS"])
    dev2 = Employee("Carol White", "Developer", 80000, "Engineering",
                    ["Python", "React", "PostgreSQL"])
    dev3 = Employee("David Lee", "Junior Developer", 65000, "Engineering",
                    ["JavaScript", "HTML", "CSS"])

    manager.add_report(dev1)
    manager.add_report(dev2)
    manager.add_report(dev3)

    print("\n1. Team structure:")
    manager.display()

    # Demonstrate uniform interface
    print(f"\n2. Team statistics:")
    print(f"   Total headcount: {manager.get_headcount()}")
    print(f"   Total salary cost: ${manager.get_total_salary():,.0f}")
    print(f"   Average salary: ${manager.get_total_salary() / manager.get_headcount():,.0f}")


def demonstrate_multi_level_hierarchy():
    """Demonstrate a multi-level organizational hierarchy."""
    print("\n" + "=" * 70)
    print("MULTI-LEVEL HIERARCHY")
    print("=" * 70)

    # Create CEO
    ceo = Manager("Sarah Williams", "CEO", 250000, "Executive", EmployeeType.CEO)

    # Engineering department
    vp_eng = Manager("John Davis", "VP Engineering", 180000,
                     "Engineering", EmployeeType.VP)

    eng_manager1 = Manager("Emily Brown", "Engineering Manager", 130000, "Engineering")
    eng_manager1.add_report(Employee("Mike Chen", "Senior Developer", 100000,
                                     "Engineering", ["Python", "Go", "Docker"]))
    eng_manager1.add_report(Employee("Lisa Wang", "Developer", 85000,
                                     "Engineering", ["Python", "React"]))

    eng_manager2 = Manager("Tom Wilson", "Engineering Manager", 130000, "Engineering")
    eng_manager2.add_report(Employee("Anna Martinez", "Senior Developer", 105000,
                                     "Engineering", ["Java", "Kubernetes"]))
    eng_manager2.add_report(Employee("Chris Johnson", "Developer", 85000,
                                     "Engineering", ["Java", "Spring"]))
    eng_manager2.add_report(Employee("Nina Patel", "Junior Developer", 70000,
                                     "Engineering", ["JavaScript", "TypeScript"]))

    vp_eng.add_report(eng_manager1)
    vp_eng.add_report(eng_manager2)

    # Sales department
    vp_sales = Manager("Robert Taylor", "VP Sales", 170000, "Sales", EmployeeType.VP)

    sales_manager = Manager("Jennifer Adams", "Sales Manager", 110000, "Sales")
    sales_manager.add_report(Employee("Mark Thompson", "Senior Sales Rep", 90000,
                                      "Sales", ["B2B", "SaaS"]))
    sales_manager.add_report(Employee("Sandra Lee", "Sales Rep", 75000,
                                      "Sales", ["B2B"]))

    vp_sales.add_report(sales_manager)

    # HR department
    hr_director = Manager("Patricia Green", "HR Director", 140000, "HR",
                          EmployeeType.DIRECTOR)
    hr_director.add_report(Employee("Kevin White", "HR Manager", 95000, "HR",
                                    ["Recruiting", "Benefits"]))
    hr_director.add_report(Employee("Michelle Brown", "HR Coordinator", 60000, "HR",
                                    ["Onboarding"]))

    # Build the organization
    ceo.add_report(vp_eng)
    ceo.add_report(vp_sales)
    ceo.add_report(hr_director)

    print("\n1. Complete organization structure:")
    ceo.display()

    print(f"\n2. Company statistics:")
    print(f"   Total employees: {ceo.get_headcount()}")
    print(f"   Total salary cost: ${ceo.get_total_salary():,.0f}")
    print(f"   Number of managers: {len(ceo.get_managers())}")

    print(f"\n3. Department breakdown:")
    for dept, count in ceo.get_department_breakdown().items():
        print(f"   {dept}: {count} employees")

    # Demonstrate queries at different levels
    print(f"\n4. Salary costs by division:")
    print(f"   Engineering: ${vp_eng.get_total_salary():,.0f} "
          f"({vp_eng.get_headcount()} people)")
    print(f"   Sales: ${vp_sales.get_total_salary():,.0f} "
          f"({vp_sales.get_headcount()} people)")
    print(f"   HR: ${hr_director.get_total_salary():,.0f} "
          f"({hr_director.get_headcount()} people)")

    return ceo


def demonstrate_search_operations(ceo: Manager):
    """Demonstrate searching through the organization."""
    print("\n" + "=" * 70)
    print("SEARCH OPERATIONS")
    print("=" * 70)

    # Search for specific employees
    print("\n1. Find employee 'Mike Chen':")
    result = ceo.find_by_name("Mike Chen")
    if result:
        print(f"   Found: {result.name} - {result.title}")
        print(f"   Salary: ${result.salary:,.0f}")
        if isinstance(result, Employee):
            print(f"   Skills: {', '.join(result.skills)}")

    print("\n2. Find manager 'Emily Brown':")
    result = ceo.find_by_name("Emily Brown")
    if result:
        print(f"   Found: {result.name} - {result.title}")
        print(f"   Reports: {result.get_headcount() - 1} direct reports")
        print(f"   Team salary: ${result.get_total_salary():,.0f}")

    print("\n3. Find VP 'John Davis':")
    result = ceo.find_by_name("John Davis")
    if result:
        print(f"   Found: {result.name} - {result.title}")
        print(f"   Division size: {result.get_headcount()} people")
        print(f"   Division budget: ${result.get_total_salary():,.0f}")


def demonstrate_restructuring(ceo: Manager):
    """Demonstrate organizational restructuring."""
    print("\n" + "=" * 70)
    print("ORGANIZATIONAL RESTRUCTURING")
    print("=" * 70)

    # Find the engineering VP
    vp_eng = ceo.find_by_name("John Davis")

    print("\n1. Current Engineering structure:")
    vp_eng.display()

    print(f"\n   Engineering headcount: {vp_eng.get_headcount()}")
    print(f"   Engineering salary cost: ${vp_eng.get_total_salary():,.0f}")

    # Add a new team
    print("\n2. Adding new DevOps team...")
    devops_manager = Manager("Alex Rivera", "DevOps Manager", 135000, "Engineering")
    devops_manager.add_report(Employee("Sam Wilson", "DevOps Engineer", 110000,
                                       "Engineering", ["AWS", "Terraform", "Jenkins"]))
    devops_manager.add_report(Employee("Rachel Kim", "DevOps Engineer", 105000,
                                       "Engineering", ["Azure", "Docker", "Kubernetes"]))

    vp_eng.add_report(devops_manager)

    print("\n3. Updated Engineering structure:")
    vp_eng.display()

    print(f"\n   New engineering headcount: {vp_eng.get_headcount()}")
    print(f"   New engineering salary cost: ${vp_eng.get_total_salary():,.0f}")
    print(f"   Increase: {vp_eng.get_headcount() - 8} people")


def demonstrate_uniform_treatment():
    """
    Demonstrate treating individuals and teams uniformly.
    This is the key benefit of the Composite pattern.
    """
    print("\n" + "=" * 70)
    print("UNIFORM TREATMENT - KEY BENEFIT")
    print("=" * 70)

    # Create different organizational units
    org_units: List[OrganizationComponent] = []

    # An individual employee
    org_units.append(Employee("Individual IC", "Developer", 90000,
                              "Engineering", ["Python"]))

    # A small team
    small_team = Manager("Small Team Lead", "Team Lead", 110000, "Engineering")
    small_team.add_report(Employee("Dev1", "Developer", 85000, "Engineering", ["Java"]))
    small_team.add_report(Employee("Dev2", "Developer", 85000, "Engineering", ["Python"]))
    org_units.append(small_team)

    # A large department
    large_dept = Manager("Department Head", "Director", 150000,
                         "Engineering", EmployeeType.DIRECTOR)

    team1 = Manager("Manager1", "Manager", 120000, "Engineering")
    team1.add_report(Employee("Dev3", "Developer", 80000, "Engineering", ["Go"]))
    team1.add_report(Employee("Dev4", "Developer", 80000, "Engineering", ["Rust"]))

    team2 = Manager("Manager2", "Manager", 120000, "Engineering")
    team2.add_report(Employee("Dev5", "Developer", 80000, "Engineering", ["C++"]))
    team2.add_report(Employee("Dev6", "Developer", 80000, "Engineering", ["C#"]))

    large_dept.add_report(team1)
    large_dept.add_report(team2)
    org_units.append(large_dept)

    print("\n1. Different organizational units:")
    print("   (Notice: same interface works for individual, team, and department)\n")

    for unit in org_units:
        print(f"   {unit.name} ({unit.title}):")
        print(f"   - Headcount: {unit.get_headcount()}")
        print(f"   - Total salary: ${unit.get_total_salary():,.0f}")
        print(f"   - Avg salary: ${unit.get_total_salary() / unit.get_headcount():,.0f}\n")

    print("2. Uniform operations:")
    print("   Same methods work regardless of hierarchy level:")
    total_headcount = sum(unit.get_headcount() for unit in org_units)
    total_salary = sum(unit.get_total_salary() for unit in org_units)
    print(f"   - Combined headcount: {total_headcount}")
    print(f"   - Combined salary: ${total_salary:,.0f}")


def demonstrate_reporting():
    """Demonstrate various reporting capabilities."""
    print("\n" + "=" * 70)
    print("REPORTING CAPABILITIES")
    print("=" * 70)

    # Build organization
    ceo = Manager("CEO", "Chief Executive Officer", 300000, "Executive", EmployeeType.CEO)

    # Tech division
    cto = Manager("CTO", "Chief Technology Officer", 220000, "Technology", EmployeeType.VP)

    eng_mgr = Manager("Eng Manager", "Engineering Manager", 140000, "Technology")
    eng_mgr.add_report(Employee("Dev1", "Senior Dev", 110000, "Technology", ["Python"]))
    eng_mgr.add_report(Employee("Dev2", "Dev", 90000, "Technology", ["JavaScript"]))
    eng_mgr.add_report(Employee("Dev3", "Junior Dev", 75000, "Technology", ["Python"]))

    cto.add_report(eng_mgr)
    cto.add_report(Employee("Architect", "Solutions Architect", 150000,
                            "Technology", ["AWS", "System Design"]))

    # Business division
    coo = Manager("COO", "Chief Operating Officer", 210000, "Operations", EmployeeType.VP)
    coo.add_report(Employee("Ops1", "Operations Manager", 100000, "Operations", ["Logistics"]))
    coo.add_report(Employee("Ops2", "Operations Specialist", 80000, "Operations", ["Process"]))

    ceo.add_report(cto)
    ceo.add_report(coo)

    print("\n1. Executive Summary:")
    print(f"   Total Company Headcount: {ceo.get_headcount()}")
    print(f"   Total Annual Salary Cost: ${ceo.get_total_salary():,.0f}")
    print(f"   Average Salary: ${ceo.get_total_salary() / ceo.get_headcount():,.0f}")

    print("\n2. Division Breakdown:")
    all_employees = ceo.get_all_employees()
    departments = {}
    for emp in all_employees:
        dept = emp.department
        if dept not in departments:
            departments[dept] = []
        departments[dept].append(emp)

    for dept, emps in departments.items():
        total = sum(e.get_total_salary() for e in emps)
        print(f"   {dept}:")
        print(f"     - Headcount: {len(emps)}")
        print(f"     - Salary Cost: ${total:,.0f}")
        print(f"     - Avg Salary: ${total / len(emps):,.0f}")

    print("\n3. Management Layers:")
    managers = ceo.get_managers()
    print(f"   Total Managers: {len(managers)}")
    print(f"   Management Cost: ${sum(m.salary for m in managers):,.0f}")
    print(f"   Manager/IC Ratio: 1:{(ceo.get_headcount() - len(managers)) / len(managers):.1f}")


def main():
    """Main demonstration function."""
    print("\n" + "=" * 70)
    print("COMPOSITE PATTERN - ORGANIZATIONAL HIERARCHY")
    print("=" * 70)
    print("\nThe Composite pattern naturally represents organizational structures")
    print("where both individual employees and entire departments share a common")
    print("interface, allowing uniform treatment regardless of hierarchy level.")

    demonstrate_basic_hierarchy()
    ceo = demonstrate_multi_level_hierarchy()
    demonstrate_search_operations(ceo)
    demonstrate_restructuring(ceo)
    demonstrate_uniform_treatment()
    demonstrate_reporting()

    print("\n" + "=" * 70)
    print("KEY INSIGHTS:")
    print("=" * 70)
    print("1. Individual employees (leaves) and managers (composites) share interface")
    print("2. Operations cascade through the hierarchy automatically")
    print("3. Statistics aggregation works recursively (salary, headcount)")
    print("4. Easy to restructure organization by moving subtrees")
    print("5. Same queries work at any level (team, department, company)")
    print("\nCommon Use Cases:")
    print("- Organizational charts and HR systems")
    print("- Cost center hierarchies in accounting")
    print("- Territory hierarchies in sales systems")
    print("- Military chain of command structures")


if __name__ == "__main__":
    main()

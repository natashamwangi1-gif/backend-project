from models.community import Community
from models.members import Member
from models.report import Report
from storage.json_manager import JsonManager

class FixMyBlockCLI:
    def __init__(self):
        self.storage = JsonManager("data/db.json")
        self.communities, self.members, self.reports = self.storage.load_all()

    def _save(self):
        self.storage.save_all(self.communities, self.members, self.reports)

    def _find_by_id(self, collection, item_id):
        return next((item for item in collection if item.id == item_id.strip()), None)

    def run(self):
        while True:
            print("\n" + "=" * 45)
            print(" FixMyBlock community cli")
            print("=" * 45)
            print("1. Create Community")
            print("2. View All Communities & Details")
            print("3. Register Member to Community")
            print("4. View All Members")
            print("5. Submit New Issue Report")
            print("6. View All Reports")
            print("7. Update Report Status")
            print("8. support a Report (Many-to-Many)")
            print("9. Delete a Report")
            print("0. Save & Exit")
            print("=" * 45)

            choice = input("Select an option (0-9): ").strip()

            try:
                if choice == "1":
                    self.create_community()
                elif choice == "2":
                    self.view_communities()
                elif choice == "3":
                    self.register_member()
                elif choice == "4":
                    self.view_members()
                elif choice == "5":
                    self.create_report()
                elif choice == "6":
                    self.view_reports()
                elif choice == "7":
                    self.update_report_status()
                elif choice == "8":
                    self.report()
                elif choice == "9":
                    self.delete_report()
                elif choice == "0":
                    self._save()
                    print("All changes saved, goodbye!")
                    break
                else:
                    print(" Invalid option. Please enter a number between 0 and 9")
            except ValueError as e:
                print(f" Validation Error: {e}")
            except Exception as e:
                print(f"Unexpected Error: {e}")

    
    def create_community(self):
        name = input("Enter community/estate name: ")
        location = input("Enter location (e.g., Juja, Kiambu): ")
        community = Community(name=name, location=location)
        self.communities.append(community)
        self._save()
        print(f"Created: {community}")

    def view_communities(self):
        if not self.communities:
            print("No communities found.")
            return
        print("\n--- COMMUNITIES ---")

        for c in self.communities:
            c_members = c.get_members(self.members)
            c_reports = c.get_reports(self.reports)
            print(f"{c} | Members: {len(c_members)} | Reports: {len(c_reports)}")

    
    def register_member(self):
        self.view_communities()
        if not self.communities:
            print(" Create a community first before registering a member")
            return
        
        community_id = input("Enter Community id: ")
        if not self._find_by_id(self.communities, community_id):
            raise ValueError("Community id not found")

        name = input("Enter member full name: ")
        email = input("Enter member email: ")
        role = input("Enter role (Resident / Admin / Contractor) [default: Resident]: ").strip() or "Resident"

        member = Member(name=name, email=email, community_id=community_id.strip(), role=role)
        self.members.append(member)
        self._save()
        print(f"Registered: {member}")

    def view_members(self):
        if not self.members:
            print("No members registered yet")
            return
        
        print("\n--- MEMBERS ---")
        for m in self.members:
            comm = self._find_by_id(self.communities, m.community_id)
            comm_name = comm.name if comm else "Unknown"
            print(f"{m} | Community: {comm_name} | Supports Given: {len(m.report_ids)}")

    
    def create_report(self):
        self.view_communities()
        if not self.communities or not self.members:
            print(" You need at least one community and one member to submit a report")
            return

        community_id = input("Enter Community id: ")
        if not self._find_by_id(self.communities, community_id):
            raise ValueError("Community id not found.")

        self.view_members()
        author_id = input("Enter Author (Member) id: ")
        if not self._find_by_id(self.members, author_id):
            raise ValueError("Member id not found.")

        title = input("Enter issue title (e.g., Broken Streetlight): ")
        description = input("Enter issue description: ")

        report = Report(
            title=title,
            description=description,
            community_id=community_id.strip(),
            author_id=author_id.strip(),
        )
        self.reports.append(report)
        self._save()
        print(f" Report submitted: {report}")

    def view_reports(self):
        if not self.reports:
            print("No reports have been submitted yet")
            return
        
        print("\n--- ISSUE REPORTS ---")
        for r in self.reports:
            comm = self._find_by_id(self.communities, r.community_id)
            author = self._find_by_id(self.members, r.author_id)
            supporters =[m.name for m in self.members if m.id in r.supporter_ids]
            supporter_names=",".join(supporters)if supporters else "none yet"
        
            comm_name = comm.name if comm else "Unknown"
            author_name = author.name if author else "Unknown"
            print(f"{r} | Community: {comm_name} | By: {author_name}")
            print(f"   Details: {r.description}")
            print(f" supported by ({len(supporters)}):{supporter_names}")

    def update_report_status(self):
        self.view_reports()
        if not self.reports:
            return
        
        report_id = input("Enter Report id to update: ")
        report = self._find_by_id(self.reports, report_id)
        if not report:
            raise ValueError("Report id not found.")

        new_status = input("Enter new status (Open / In Progress / Resolved): ")
        report.status = new_status
        self._save()
        print(f"Updated: {report}")

    def report(self):
        self.view_members()
        if not self.members or not self.reports:
            print("Need existing members and reports")
            return
        
        member_id = input("Enter your Member id: ")
        member = self._find_by_id(self.members, member_id)
        if not member:
            raise ValueError("Member id not found")

        self.view_reports()
        report_id = input("Enter Report id: ")
        report = self._find_by_id(self.reports, report_id)
        if not report:
            raise ValueError("Report id not found")

        member.support_report(report)
        self._save()
        print(f"{member.name} reported'{report.title}'! Total reports: {len(report.supporter_ids)}")

    def delete_report(self):
        self.view_reports()
        if not self.reports:
            return
        report_id = input("Enter Report id to delete: ")
        report = self._find_by_id(self.reports, report_id)
        if not report:
            raise ValueError("Report id not found")

        self.reports.remove(report)
        for m in self.members:
            if report.id in m.report_ids:
                m.report_ids.remove(report.id)
        self._save()
        print(f" Deleted report '{report.title}'.")
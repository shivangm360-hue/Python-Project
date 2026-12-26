# Week 2 Review Notes

## 1. What to show on GitHub (in this order)
1. Commits tab: daily commits from all members this week
2. docs/ folder: architecture notes, seed data plan, seed field mapping, demo users guide
3. scripts/ folder: demo data generators and README
4. Each member's module code and tests

## 2. Architecture, schema and seed data (Renuka)
- Architecture notes explain the layers, the request flow, the Django apps and who owns each one.
- Seed data plan lists what demo data will be created: 1 Admin, 2 HR, 20 employees, 5 departments, 3 leave types, 30 days of attendance and about 30 leave requests.
- The demo data scripts build fictional data with a fixed random seed, so every run gives the same data.
- The seed field mapping connects each demo field to the model field, so the loader matches the real models.
- The demo users guide lists the accounts used in the demo.

## 3. Week 2 summary
This week the team moved from design to building. The design documents were already complete, so the work was in the Django apps (employees, attendance, leave and payroll) and in preparing demo data for the demo and the tests.

## 4. Next week (Week 3)
- Payroll records, payslip generation and download
- Email notifications and notification logs
- Audit logging
- Integration tests
- Loading the demo data into the database with the seed loader

## 5. Likely questions and answers
- Why fictional data? To protect privacy and to keep the demo repeatable.
- Why a fixed random seed? The same data appears on every run, so tests and demos are predictable.
- How is the demo data loaded? A loader script reads the generated data and saves it using the Django models.

## 6. Checklist before the review
- [ ] Everyone pushed their Week 2 commits
- [ ] Files are in the right folders (docs/, scripts/, apps/, tests/)
- [ ] Review sheet updated with Week 2 progress
- [ ] Each member knows what to say about their part

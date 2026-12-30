    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["employee", "period"],
                name="unique_payroll_per_employee_period",
            )
        ]

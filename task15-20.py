# TASK 15: Gross Salary & NHIF
def calculate_gross_salary(basic_salary, benefits):
    return basic_salary + benefits


def calculate_nhif(gross_salary):
    """Calculates NHIF deduction based on standard Kenya NHIF brackets."""
    if gross_salary <= 5999:
        return 150
    elif gross_salary <= 7999:
        return 300
    elif gross_salary <= 11999:
        return 400
    elif gross_salary <= 14999:
        return 500
    elif gross_salary <= 19999:
        return 600
    elif gross_salary <= 24999:
        return 750
    elif gross_salary <= 29999:
        return 850
    elif gross_salary <= 34999:
        return 900
    elif gross_salary <= 39999:
        return 950
    elif gross_salary <= 44999:
        return 1000
    elif gross_salary <= 49999:
        return 1100
    elif gross_salary <= 59999:
        return 1200
    elif gross_salary <= 69999:
        return 1300
    elif gross_salary <= 79999:
        return 1400
    elif gross_salary <= 89999:
        return 1500
    elif gross_salary <= 99999:
        return 1600
    else:
        return 1700


# TASK 16: NSSF (6% of Gross Salary, capped at 18,000 gross)
def calculate_nssf(gross_salary, rate=0.06):
    if gross_salary > 18000:
        return 18000 * rate
    return gross_salary * rate


# TASK 17: NHDF (1.5% of Gross Salary)
def calculate_nhdf(gross_salary, rate=0.015):
    return gross_salary * rate


# TASK 18: Taxable Income
def calculate_taxable_income(gross_salary, nssf, nhdf, nhif):
    return gross_salary - (nssf + nhdf + nhif)


# TASK 19: PAYE (Finance Act 2023 Bands with KES 2,400 Personal Relief)
def calculate_payee(taxable_income):
    personal_relief = 2400

    # Minimum taxable income is KES 24,001 per month
    if taxable_income <= 24000:
        return 0

    if taxable_income <= 32333:
        gross_tax = (24000 * 0.10) + ((taxable_income - 24000) * 0.25)
    elif taxable_income <= 500000:
        gross_tax = (
            (24000 * 0.10)
            + (8333 * 0.25)
            + ((taxable_income - 32333) * 0.30)
        )
    elif taxable_income <= 800000:
        gross_tax = (
            (24000 * 0.10)
            + (8333 * 0.25)
            + (467667 * 0.30)
            + ((taxable_income - 500000) * 0.325)
        )
    else:
        gross_tax = (
            (24000 * 0.10)
            + (8333 * 0.25)
            + (467667 * 0.30)
            + (300000 * 0.325)
            + ((taxable_income - 800000) * 0.35)
        )

    payee = gross_tax - personal_relief
    return max(0, payee)


# TASK 20: Net Salary
def calculate_net_salary(gross_salary, nhif, nhdf, nssf, payee):
    return gross_salary - (nhif + nhdf + nssf + payee)


# --- Main Program ---
def main():
    basic_salary = float(input("Enter Basic Salary (KES): "))
    benefits = float(input("Enter Benefits (KES): "))

    # Task 15
    gross_salary = calculate_gross_salary(basic_salary, benefits)
    nhif = calculate_nhif(gross_salary)

    # Task 16
    nssf = calculate_nssf(gross_salary)

    # Task 17
    nhdf = calculate_nhdf(gross_salary)

    # Task 18
    taxable_income = calculate_taxable_income(gross_salary, nssf, nhdf, nhif)

    # Task 19
    payee = calculate_payee(taxable_income)

    # Task 20
    net_salary = calculate_net_salary(gross_salary, nhif, nhdf, nssf, payee)

    print("\n--- Payroll Breakdown ---")
    print(f"Gross Salary:    KES {gross_salary:,.2f}")
    print(f"NHIF Deduction:  KES {nhif:,.2f}")
    print(f"NSSF Deduction:  KES {nssf:,.2f}")
    print(f"NHDF Deduction:  KES {nhdf:,.2f}")
    print(f"Taxable Income:  KES {taxable_income:,.2f}")
    print(f"PAYE Tax:        KES {payee:,.2f}")
    print(f"Net Salary:      KES {net_salary:,.2f}")


if __name__ == "__main__":
    main()
def print_trip_summary(destination, country, days, budget, currency, travel_month):
    """
    Prints a formatted trip summary for KelanaAI.

    Args:
        destination  (str)   : Name of the travel destination
        country      (str)   : Country of the destination
        days         (int)   : Number of travel days
        budget       (float) : Total travel budget
        currency     (str)   : Currency code (e.g. USD, IDR)
        travel_month (str)   : Month of travel
    """
    print("\n========================")
    print("       KelanaAI         ")
    print("========================")
    print(f"Destination  : {destination}")
    print(f"Country      : {country}")
    print(f"Days         : {days}")
    print(f"Budget       : {budget:,.2f} {currency}")
    print(f"Currency     : {currency}")
    print(f"Travel Month : {travel_month}")
    print("========================\n")


def main():
    print("\nWelcome to KelanaAI - Your Smart Travel Planner!")
    print("-------------------------------------------------")

    destination  = input("Enter destination     : ").strip()
    country      = input("Enter country         : ").strip()
    days         = int(input("Enter number of days  : ").strip())
    budget       = float(input("Enter budget          : ").strip())
    currency     = input("Enter currency (e.g. USD, IDR) : ").strip().upper()
    travel_month = input("Enter travel month    : ").strip()

    print_trip_summary(destination, country, days, budget, currency, travel_month)


if __name__ == "__main__":
    main()

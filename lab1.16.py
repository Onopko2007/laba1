import random
import itertools
from datetime import datetime, timedelta
def make_groups(teams):
    random.shuffle(teams)
    return [teams[i:i + 4] for i in range(0, 16, 4)]
def wednesday_series(start_date, count):
    """Генератор дат по средам раз в 2 недели, начиная с ближайшей среды ≥ start_date."""
    days_ahead = (3 - start_date.isoweekday()) % 7  
    current = start_date + timedelta(days=days_ahead)
    for _ in range(count):
        yield current
        current += timedelta(weeks=2)
def main():
    teams = [
        "Team A", "Team B", "Team C", "Team D",
        "Team E", "Team F", "Team G", "Team H",
        "Team I", "Team J", "Team K", "Team L",
        "Team M", "Team N", "Team O", "Team P",
    ]
    groups = make_groups(teams)
    for i, group in enumerate(groups, start=1):
        print(f"Группа {i}: {', '.join(group)}")
    print()
    start = datetime(datetime.now().year, 9, 14, 22, 45) 
    for gi, group in enumerate(groups, start=1):
        print(f"Календарь игр группы {gi}:")
        matches = list(itertools.combinations(group, 2))
        dates = list(wednesday_series(start, len(matches)))
        for (home, away), dt in zip(matches, dates):
            print(f"{dt.strftime('%d/%m/%Y, %H:%M')} — {home} vs {away}")
        print()
if __name__ == "__main__":
    main()


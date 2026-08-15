import json
import os
from pathlib import Path

from .models import CarMake, CarModel


def car_records_path():
    """Locate the dealership dataset bundled with the repo."""
    candidates = [
        Path(__file__).resolve().parent.parent / 'database' / 'data' / 'car_records.json',
        Path(__file__).resolve().parent.parent / 'database' / 'car_records.json',
        Path(__file__).resolve().parent.parent / 'data' / 'car_records.json',
    ]
    for c in candidates:
        if c.exists():
            return c
    return None


def initiate():
    """Populate CarMake / CarModel from the bundled dataset."""
    if CarModel.objects.count() > 0:
        print("Populate skipped: CarModel data already present")
        return

    path = car_records_path()
    if path is None:
        print("Populate warning: car_records.json not found, skipping")
        return

    with open(path, encoding='utf-8') as f:
        records = json.load(f).get('cars', [])

    # Distinct makes, preserving a stable order.
    makes = {str(r.get('make')) for r in records if r.get('make')}
    make_objs = {m: CarMake.objects.create(name=m, description=f"{m} vehicles") for m in sorted(makes)}

    created = 0
    for r in records:
        make = str(r.get('make'))
        model = str(r.get('model'))
        if not make or not model:
            continue
        CarModel.objects.create(
            car_make=make_objs[make],
            dealer_id=int(r.get('dealer_id', 0)),
            name=model,
            car_type=str(r.get('bodyType', 'Sedan')),
            year=int(r.get('year', 2020)),
        )
        created += 1

    print(f"Populate done: {len(make_objs)} makes, {created} models")
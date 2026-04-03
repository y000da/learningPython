from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import Session
from alchemy_models import Person, Email, Base

def display_info(session):
    emails = select(Email)
    print("All emails:")
    for email in session.scalars(emails):
        print(f" - {email.person.name} <{email.email}>")

    people = session.scalar(select(func.count()).select_from(Person))
    emails = session.scalar(select(func.count()).select_from(Email))

    print("Summary:")
    print(f" {people=}, {emails=}")

engine = create_engine("sqlite:///:memory:")
Base.metadata.create_all(engine)

with Session(engine) as session:
    magnus = Person(name="Magnus The Red", age=332)
    russ = Person(name="Leman Russ", age=332)

    russ.emails = [
            Email(email="russ@fenris.com"),
            Email(email="not_russ@fenris.com"),
            ]

    magnus.emails.append(Email(email="the_smartest@prospero.com"))
    magnus.emails.append(Email(email="infinite_foolishness@prospero.com"))
    magnus.emails.append(Email(email="warp_master@prospero.com"))

    session.add(magnus)
    session.add(russ)
    session.commit()

    russ = session.scalar(select(Person).where(Person.name.like("Leman%")))
    print(russ, russ.emails)

    magnus = session.scalar(select(Person).where(Person.name == "Magnus The Red"))
    print(magnus, magnus.emails)

    russ_id = russ.id
    del russ

    display_info(session)
    russ = session.get(Person, russ_id)
    session.delete(russ)
    session.commit()

    display_info(session)

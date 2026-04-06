from sqlalchemy.orm import Session
from app.models.record import Record

def create_record(db: Session, data, user_id: int):
    record = Record(**data.dict(), user_id=user_id)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

def get_records(db: Session):
    return db.query(Record).all()

def delete_record(db: Session, record_id: int):
    record = db.query(Record).get(record_id)
    if record:
        db.delete(record)
        db.commit()
    return record
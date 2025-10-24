from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from typing import List
from datetime import timedelta, datetime

# Impor dari file lain dalam direktori backend
import models, schemas, database

# Membuat semua tabel di database (jika belum ada)
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="Campus Event API",
    description="API untuk platform pendaftaran event kampus.",
    version="1.0.0"
)

# --- Middleware CORS ---
# Mengizinkan frontend (berjalan di domain lain) untuk mengakses API ini
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Atau spesifikasikan domain frontend Anda, misal: ["http://127.0.0.1:5500"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- Konfigurasi Autentikasi (Tugas Bonus) ---
SECRET_KEY = "INI_ADALAH_SECRET_KEY_YANG_SANGAT_RAHASIA"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# --- Fungsi Helper ---
def get_db():
    """Dependency untuk mendapatkan sesi database."""
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    """Membuat token JWT."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_admin(token: str = Depends(oauth2_scheme)):
    """Dependency untuk memverifikasi token dan memastikan pengguna adalah admin."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None or username != "admin": # Hanya user 'admin' yang diizinkan
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    return username


# --- Endpoint Autentikasi ---
@app.post("/token", response_model=schemas.Token, tags=["Authentication"])
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Endpoint untuk mendapatkan token akses (admin)."""
    # Untuk demo, username & password di-hardcode.
    if not (form_data.username == "admin" and form_data.password == "admin123"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": form_data.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


# --- Endpoint untuk Event ---
@app.get("/events", response_model=List[schemas.Event], tags=["Events"])
def get_all_events(db: Session = Depends(get_db)):
    """Menampilkan semua event yang tersedia."""
    return db.query(models.Event).all()

@app.post("/events", response_model=schemas.Event, status_code=status.HTTP_201_CREATED, tags=["Events"])
def create_event(event: schemas.EventCreate, db: Session = Depends(get_db), admin: str = Depends(get_current_admin)):
    """Membuat event baru (hanya admin)."""
    db_event = models.Event(**event.dict())
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

@app.put("/events/{event_id}", response_model=schemas.Event, tags=["Events"])
def update_event(event_id: int, event: schemas.EventCreate, db: Session = Depends(get_db), admin: str = Depends(get_current_admin)):
    """Mengubah data event berdasarkan ID (hanya admin)."""
    db_event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    for key, value in event.dict().items():
        setattr(db_event, key, value)
        
    db.commit()
    db.refresh(db_event)
    return db_event

@app.delete("/events/{event_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Events"])
def delete_event(event_id: int, db: Session = Depends(get_db), admin: str = Depends(get_current_admin)):
    """Menghapus event berdasarkan ID (hanya admin)."""
    db_event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    db.delete(db_event)
    db.commit()
    return

# --- Endpoint untuk Pendaftaran ---
@app.post("/register", response_model=schemas.Participant, status_code=status.HTTP_201_CREATED, tags=["Participants"])
def register_participant(participant: schemas.ParticipantCreate, db: Session = Depends(get_db)):
    """Mendaftarkan peserta baru ke sebuah event."""
    db_event = db.query(models.Event).filter(models.Event.id == participant.event_id).first()
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")

    participant_count = db.query(models.Participant).filter(models.Participant.event_id == participant.event_id).count()
    if participant_count >= db_event.quota:
        raise HTTPException(status_code=400, detail="Event quota is full")

    db_participant = models.Participant(**participant.dict())
    db.add(db_participant)
    db.commit()
    db.refresh(db_participant)
    return db_participant

@app.get("/participants", response_model=List[schemas.Participant], tags=["Participants"])
def get_all_participants(db: Session = Depends(get_db)):
    """Menampilkan semua peserta yang terdaftar di semua event."""
    return db.query(models.Participant).all()

@app.get("/events/{event_id}/participants", response_model=List[schemas.Participant], tags=["Participants"])
def get_participants_by_event(event_id: int, db: Session = Depends(get_db)):
    """Menampilkan semua peserta yang terdaftar untuk event tertentu."""
    db_event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    return db.query(models.Participant).filter(models.Participant.event_id == event_id).all()

@app.get("/events/{event_id}", response_model=schemas.Event, tags=["Events"])
def get_event_by_id(event_id: int, db: Session = Depends(get_db)):
    """Menampilkan detail event berdasarkan ID."""
    db_event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    return db_event
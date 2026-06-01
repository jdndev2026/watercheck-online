from fastapi import HTTPException
from sqlalchemy import and_, or_
from sqlalchemy.orm import Session
from models.schemas import Watercheck, Estandares
from services.email_service import send_watercheck_email

def process_water_quality(db: Session, watercheck: Watercheck):
    estandar = db.query(Estandares).filter(Estandares.id == watercheck.estandar_id).first()

    if not estandar:
        return

    if estandar.potable == 0 and watercheck.correo_enviado_hoy == 0:
        send_watercheck_email(db, watercheck.id, watercheck.id_ultima_medicion)
        watercheck.correo_enviado_hoy = 1
        
        
def get_estandar_id( db: Session, nivel_tds: float, nivel_turbidez: float ):
    
    estandars_obtenidos = db.query(Estandares).filter(
        or_(
            and_(
                Estandares.tds_min <= nivel_tds,
                nivel_tds < Estandares.tds_max
            ),
            and_(
                Estandares.turbidez_min <= nivel_turbidez,
                nivel_turbidez < Estandares.turbidez_max
            )
        )
    ).all()
    
    if not estandars_obtenidos:
        raise HTTPException(
            status_code=400,
            detail="Las mediciones no corresponden a ningún estándar válido"
        )
        
    estandar_mayor = max(estandars_obtenidos, key=lambda estandar: estandar.id)
    
    return estandar_mayor.id
from database import SessionLocal
from sqlalchemy import text
import json


def normalize_date(value):
    if not value or value in ("NOT FOUND", ""):
        return None
    return value


def save_parsing_result(result: dict):
    db = SessionLocal()

    try:
        certificates = result.get("metadata", {}).get("certificates", [])

        if not certificates:
            raise ValueError("No certificates found")

        sql = text("""
            INSERT INTO public.parsing_results (
                nosert,
                noreg,
                nmkpl,
                jenis_sert,
                jenis_survey,
                divisi,
                lokasi_survey,
                mem01,
                tgl_sert,
                tgl_berlaku,
                tgl_survey1,
                tgl_survey2,
                raw_result,
                created_at,
                updated_at
            ) VALUES (
                :nosert,
                :noreg,
                :nmkpl,
                :jenis_sert,
                :jenis_survey,
                :divisi,
                :lokasi_survey,
                :mem01,
                :tgl_sert,
                :tgl_berlaku,
                :tgl_survey1,
                :tgl_survey2,
                :raw_result,
                NOW(),
                NOW()
            )
        """)

        for cert in certificates:
            data = cert.get("extracted_fields", {})

            print("INSERTING CERT:", data)  # 🔥 DEBUG

            db.execute(sql, {
                "nosert": data.get("nosert"),
                "noreg": data.get("noreg"),
                "nmkpl": data.get("nmkpl"),
                "jenis_sert": data.get("jenis_sert"),
                "jenis_survey": data.get("jenis_survey"),
                "divisi": data.get("divisi"),
                "lokasi_survey": data.get("lokasi_survey"),
                "mem01": data.get("mem01"),
                "tgl_sert": normalize_date(data.get("tgl_sert")),
                "tgl_berlaku": normalize_date(data.get("tgl_berlaku")),
                "tgl_survey1": normalize_date(data.get("tgl_survey1")),
                "tgl_survey2": normalize_date(data.get("tgl_survey2")),
                "raw_result": json.dumps(cert, ensure_ascii=False)
            })

        db.commit()

    except Exception as e:
        db.rollback()
        raise RuntimeError(f"DB insert failed: {e}")

    finally:
        db.close()
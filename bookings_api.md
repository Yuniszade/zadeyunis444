# SRA-14 POST /bookings

Saves a booking with status Confirmed. Unique constraint on room_id + slot_start prevents double booking (SRA-7).

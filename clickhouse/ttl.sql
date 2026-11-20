-- Langfuse 4.80 no tiene la tabla event_log. El reemplazo es events_core.
-- observations no tiene timestamp; el tiempo de la fila es start_time.
ALTER TABLE traces MODIFY TTL toDateTime(timestamp) + INTERVAL 14 DAY;
ALTER TABLE scores MODIFY TTL toDateTime(timestamp) + INTERVAL 14 DAY;
ALTER TABLE observations MODIFY TTL toDateTime(start_time) + INTERVAL 14 DAY;
ALTER TABLE events_core MODIFY TTL toDateTime(start_time) + INTERVAL 14 DAY;

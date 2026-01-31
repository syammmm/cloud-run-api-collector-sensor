# Cloud Run API Collector Sensor

API collector untuk menerima data sensor (temperature dan moisture) dari IoT devices dan menyimpannya ke Google Cloud Monitoring.

## Deskripsi

Project ini adalah microservice yang berjalan di Google Cloud Run yang berfungsi sebagai endpoint untuk:
- Menerima data sensor dari ESP32 atau IoT devices lainnya
- Validasi data yang diterima
- Push metric ke Google Cloud Monitoring untuk monitoring dan analytics

## API Endpoint

### POST `/ingest`

Endpoint untuk mengirimkan data sensor.

**Request Body:**
```json
{
  "temperature": 28.5,
  "moisture": 65.2,
  "timestamp": 1706705000
}
```

**Parameters:**
- `temperature` (float, optional): Nilai suhu dalam Celsius
- `moisture` (float, optional): Nilai kelembaban dalam persen (0-100)
- `timestamp` (int, required): Unix epoch timestamp dari device

**Response (Success):**
```json
{
  "status": "ok"
}
```

**Response (Error):**
```json
{
  "status": "error",
  "detail": "error message"
}
```

## Custom Metrics

Data yang diterima akan disimpan ke Google Cloud Monitoring dengan metric types:
- `custom.googleapis.com/soil/temperature_celsius`: Nilai suhu
- `custom.googleapis.com/soil/moisture_percent`: Nilai kelembaban

## Deployment

Service sudah ter-deploy di Google Cloud Run. Untuk mengirim data, gunakan endpoint Cloud Run yang telah digenerate.

## Environment Variables

- `PROJECT_ID`: Google Cloud Project ID (required)

## Tech Stack

- **Framework**: Flask
- **Server**: Gunicorn
- **Google Cloud**: Cloud Monitoring API

# Start from a small Linux image that already has Python.
FROM python:3.12-slim

# Show printed text in the logs immediately.
ENV PYTHONUNBUFFERED=1

# Work inside /app and copy our code there.
WORKDIR /app
COPY app.py .

# Run as an ordinary user, not as root.
USER nobody

# Document which port the app listens on.
EXPOSE 8000

# The command that runs when the container starts.
CMD ["python", "app.py"]

import os
import django
import sys
from datetime import datetime, date

# Set up Django environment
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'doctor_dashboard_backend.settings')
django.setup()

from django.contrib.auth import get_user_model
from doctors.models import DoctorProfile, InsightArticle
from patients.models import Patient
from appointments.models import Appointment
from prescriptions.models import TimelineEvent
from notifications.models import Notification

User = get_user_model()

def seed_data():
    print("Seeding data...")
    
    # 1. Create Doctor User
    doctor_user, created = User.objects.get_or_create(
        email='arvind.sharma@ayupilot.com',
        defaults={
            'name': 'Arvind Sharma',
            'role': 'doctor',
            'is_staff': True,
            'is_superuser': True
        }
    )
    if created:
        doctor_user.set_password('doctor123')
        doctor_user.save()
        print(f"Created doctor user: {doctor_user}")
    
    # 2. Create Doctor Profile
    doctor_profile, created = DoctorProfile.objects.get_or_create(
        user=doctor_user,
        defaults={
            'specialization': 'Ayurvedic Consultant',
            'experience': 12,
            'bio': 'Specialist in Madhumeha (Diabetes) and Amavata (Arthritis).'
        }
    )
    if created:
        print(f"Created doctor profile: {doctor_profile}")

    # 3. Create Patients
    patients_data = [
        {
            'name': 'Rahul Patil', 'age': 45, 'gender': 'Male', 'phone': '+91 98765 43210',
            'email': 'rahul.patil@gmail.com', 'blood_group': 'B+', 'dosha': 'Pitta-Kapha',
            'primary_condition': 'Diabetes (Madhumeha)', 'conditions': ['Diabetes', 'Hypertension'],
            'avatar_text': 'RP'
        },
        {
            'name': 'Priya Sharma', 'age': 32, 'gender': 'Female', 'phone': '+91 91234 56789',
            'email': 'priya.sharma@mail.com', 'blood_group': 'A+', 'dosha': 'Kapha-Vata',
            'primary_condition': 'Thyroid (Hypothyroid)', 'conditions': ['Hypothyroidism', 'PCOD'],
            'avatar_text': 'PS'
        },
        {
            'name': 'Anil Kumar', 'age': 58, 'gender': 'Male', 'phone': '+91 99887 76655',
            'email': 'anil.kumar@gmail.com', 'blood_group': 'O+', 'dosha': 'Vata-Pitta',
            'primary_condition': 'Arthritis (Amavata)', 'conditions': ['Arthritis', 'Diabetes'],
            'avatar_text': 'AK'
        }
    ]
    
    patient_objs = {}
    for p_data in patients_data:
        patient, created = Patient.objects.get_or_create(
            email=p_data['email'],
            defaults=p_data
        )
        patient_objs[patient.name] = patient
        if created:
            print(f"Created patient: {patient}")

    # 4. Create Appointments
    apt_data = [
        {'patient': patient_objs['Rahul Patil'], 'date': date(2026, 3, 18), 'time': '11:30:00', 'status': 'Confirmed', 'patient_type': 'Returning', 'condition': 'Diabetes (Madhumeha)'},
        {'patient': patient_objs['Priya Sharma'], 'date': date(2026, 3, 18), 'time': '10:30:00', 'status': 'Cancelled', 'patient_type': 'Returning', 'condition': 'Thyroid (Hypothyroid)'},
        {'patient': patient_objs['Anil Kumar'], 'date': date(2026, 3, 18), 'time': '12:00:00', 'status': 'Confirmed', 'patient_type': 'New', 'condition': 'Arthritis (Amavata)'},
    ]
    
    for a_data in apt_data:
        apt, created = Appointment.objects.get_or_create(
            patient=a_data['patient'],
            date=a_data['date'],
            time=a_data['time'],
            defaults={
                'doctor': doctor_profile,
                'status': a_data['status'],
                'patient_type': a_data['patient_type'],
                'condition': a_data['condition']
            }
        )
        if created:
            print(f"Created appointment: {apt}")

    # 5. Create Insight Articles
    insights = [
        {
            'title': 'Herbal Remedies for Managing Diabetes Naturally', 'category': 'Herbal Medicine',
            'condition': 'Diabetes', 'summary': 'Explore potent Ayurvedic herbs...', 'read_time': '5 min', 'tag': 'Diabetes'
        },
        {
            'title': 'Ayurvedic Diet Plan for Madhumeha', 'category': 'Diet & Nutrition',
            'condition': 'Diabetes', 'summary': 'A comprehensive guide...', 'read_time': '8 min', 'tag': 'Diabetes'
        }
    ]
    for insight in insights:
        obj, created = InsightArticle.objects.get_or_create(
            title=insight['title'],
            defaults=insight
        )
        if created:
            print(f"Created insight: {obj}")

    # 6. Create Notifications
    notifs = [
        {'type': 'morning', 'message': 'Good Morning Doctor Sharma! You have 6 appointments today.', 'read': False},
        {'type': 'reminder', 'message': 'Reminder: Appointment with Rahul Patil at 11:30 AM.', 'read': False},
    ]
    for n in notifs:
        Notification.objects.create(
            user=doctor_user,
            type=n['type'],
            message=n['message'],
            read=n['read']
        )
    print("Notifications created.")

    # 7. Timeline Events
    TimelineEvent.objects.create(
        patient=patient_objs['Rahul Patil'],
        doctor=doctor_profile,
        type='diagnosis',
        title='Initial Diagnosis – Diabetes (Madhumeha)',
        description='Patient presented with increased thirst...',
        lab_values={'HbA1c': '8.2%', 'Fasting Sugar': '182 mg/dL', 'BP': '140/90 mmHg'}
    )
    print("Timeline event created.")
    
    print("Seeding completed successfully!")

if __name__ == '__main__':
    seed_data()

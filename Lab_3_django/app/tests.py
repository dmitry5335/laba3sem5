from django.test import TestCase
from django.urls import reverse
from .models import *

# Вспомогательные функции

def create_post(title="Врач"):
    return Post.objects.create(
        post_title=title,
        post_description="Тестовое описание",
        wage=50000
    )


def create_work_schedule():
    return Work_Schedule.objects.create(
        work_schedule_type="Дневная смена",
        work_start_time="09:00",
        work_finish_time="18:00"
    )


def create_client(surname="Иванов", name="Иван"):
    return Client.objects.create(
        last_name=surname,
        first_name=name,
        patronymic="Петрович",
        gender="Мужской",
        birthday="1990-01-01",
        passport_data="1234 567890",
        phone="89995556677"
    )


def create_staff():
    return Staff.objects.create(
        last_name="Докторов",
        first_name="Доктор",
        patronymic="Докторович",
        position=create_post(),
        passport_data="1111 222333",
        phone="89990001122",
        work_time=create_work_schedule()
    )


def create_service(name="Пломбирование"):
    return Service.objects.create(
        service_name=name,
        service_description="Описание услуги",
        price=1500
    )


def create_appointment():
    return Appointment.objects.create(
        client=create_client(),
        staff=create_staff(),
        diagnosis="Тестовый диагноз",
        plan_treatment="Тестовый план",
        date_visit="2024-10-10",
        time_visit="12:00",
        total_cost=2000
    )


def create_purchased_service():
    return Purchased_Service.objects.create(
        appointment=create_appointment(),
        service=create_service(),
        quantity=1,
    )

#Тесты

class ClientListViewTests(TestCase):
    def test_no_clients(self):
        response = self.client.get(reverse("clients"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Данные отсутствуют")
        self.assertQuerySetEqual(response.context["clients"], [])

    def test_one_client(self):
        client = create_client("Иванов", "Иван")
        response = self.client.get(reverse("clients"))
        self.assertQuerySetEqual(response.context["clients"], [client])
        self.assertContains(response, "Иван")

    def test_multiple_clients(self):
        client1 = create_client("Петров", "Пётр")
        client2 = create_client("Сидоров", "Сидор")
        response = self.client.get(reverse("clients"))
        self.assertQuerySetEqual(
            response.context["clients"],
            [client1, client2],
            ordered=False
        )

class StaffListViewTests(TestCase):
    def test_no_staff(self):
        response = self.client.get(reverse("staff"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Данные отсутствуют")
        self.assertQuerySetEqual(response.context["staff"], [])

    def test_one_staff(self):
        staff = create_staff()
        response = self.client.get(reverse("staff"))
        self.assertQuerySetEqual(response.context["staff"], [staff])

    def test_multiple_staff(self):
        staff1 = create_staff()
        staff2 = create_staff()
        response = self.client.get(reverse("staff"))
        self.assertQuerySetEqual(
            response.context["staff"],
            [staff1, staff2],
            ordered=False
        )

class ServicesListViewTests(TestCase):
    def test_no_services(self):
        response = self.client.get(reverse("services"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Данные отсутствуют")
        self.assertQuerySetEqual(response.context["services"], [])

    def test_one_service(self):
        service = create_service()
        response = self.client.get(reverse("services"))
        self.assertQuerySetEqual(response.context["services"], [service])

    def test_multiple_services(self):
        service1 = create_service("Услуга 1")
        service2 = create_service("Услуга 2")
        response = self.client.get(reverse("services"))
        self.assertQuerySetEqual(
            response.context["services"],
            [service1, service2],
            ordered=False
        )

class PostListViewTests(TestCase):
    def test_no_posts(self):
        response = self.client.get(reverse("post"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Данные отсутствуют")
        self.assertQuerySetEqual(response.context["posts"], [])

    def test_one_post(self):
        post = create_post()
        response = self.client.get(reverse("post"))
        self.assertQuerySetEqual(response.context["posts"], [post])

    def test_multiple_posts(self):
        post1 = create_post("Хирург")
        post2 = create_post("Терапевт")
        response = self.client.get(reverse("post"))
        self.assertQuerySetEqual(
            response.context["posts"],
            [post1, post2],
             ordered=False
        )

class AppointmentListViewTests(TestCase):
    def test_no_appointments(self):
        response = self.client.get(reverse("appointment"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Данные отсутствуют")
        self.assertQuerySetEqual(response.context["appointments"], [])

    def test_one_appointment(self):
        a = create_appointment()
        response = self.client.get(reverse("appointment"))
        self.assertQuerySetEqual(response.context["appointments"], [a])

    def test_multiple_appointments(self):
        appoint1 = create_appointment()
        appoint2 = create_appointment()
        response = self.client.get(reverse("appointment"))
        self.assertQuerySetEqual(
            response.context["appointments"],
            [appoint1, appoint2],
            ordered=False
        )

class PurchasedServicesListViewTests(TestCase):
    def test_no_purchased_services(self):
        response = self.client.get(reverse("purchased_services"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Данные отсутствуют")
        self.assertQuerySetEqual(response.context["purchased"], [])

    def test_one_purchased_service(self):
        p = create_purchased_service()
        response = self.client.get(reverse("purchased_services"))
        self.assertQuerySetEqual(response.context["purchased"], [p])

    def test_multiple_purchased_services(self):
        pur1 = create_purchased_service()
        pur2 = create_purchased_service()
        response = self.client.get(reverse("purchased_services"))
        self.assertQuerySetEqual(
            response.context["purchased"],
            [pur1, pur2],
            ordered=False
        )
# Create your tests here.

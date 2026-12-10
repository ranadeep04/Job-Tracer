from django.db import models

# Create your models here.
class Customer(models.Model):
    Name=models.CharField(max_length=20)
    Password=models.CharField(max_length=20)
    Email=models.CharField(max_length=50)
    Phone=models.CharField(max_length=10)
    Address=models.CharField(max_length=50)
    Role = models.CharField(
    max_length=20,
    choices=[
        ('user', 'User'),
        ('admin', 'Admin')
    ],
    default='user'
)


    


class JobNotification(models.Model):
    EMPLOYMENT_TYPES = (
        ('Full-Time', 'Full-Time'),
        ('Part-Time', 'Part-Time'),
        ('Internship', 'Internship'),
    )
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Closed', 'Closed'),
    )
    job_title = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200)
    job_description = models.TextField()
    job_role = models.CharField(max_length=150)
    required_skills = models.CharField(max_length=300)
    experience_required = models.CharField(max_length=100)
    job_location = models.CharField(max_length=150)
    employment_type = models.CharField(max_length=50, choices=EMPLOYMENT_TYPES, default='Full-Time')
    salary_package = models.CharField(max_length=100)
    number_of_openings = models.PositiveIntegerField(default=1)
    application_deadline = models.DateField(null=True, blank=True)
    apply_link = models.URLField(max_length=500, blank=True, default='')
    posted_date = models.DateTimeField(auto_now_add=True)
    job_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')
    company_logo = models.URLField(max_length=500, blank=True, default='https://images.unsplash.com/photo-1486406146926-c627a92ad1ab')
    posted_by = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)

# Model alias
Job = JobNotification

    

class SavedJob(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='saved_jobs'
    )

    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE
    )

    saved_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.Name} saved {self.job.job_title}"

class AppliedJob(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='applied_jobs'
    )

    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.Name} applied for {self.job.job_title}"
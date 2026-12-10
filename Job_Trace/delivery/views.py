from django.http import HttpResponse
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer, Job, JobNotification, SavedJob, AppliedJob

# Create your views here.
def index(request):
    return render(request,'delivery/index.html')
def open_signup(request):
    return render(request, 'delivery/signup.html')


def signup(request):
    if request.method == 'POST':
        username = request.POST.get('name')
        password = request.POST.get('password')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        role = request.POST.get('role', 'user')
        admin_code = request.POST.get('admin_code', '')

        if role not in ['user', 'admin']:
            return HttpResponse("Invalid role")

        if role == 'admin':
            if admin_code != settings.ADMIN_REGISTRATION_CODE:
                return HttpResponse("Invalid Admin Registration Code")

        try:
            Customer.objects.get(Name=username)
            return HttpResponse("Duplicate username")
        except Customer.DoesNotExist:
            Customer.objects.create(
                Name=username,
                Password=password,
                Email=email,
                Phone=phone,
                Address=address,
                Role=role
            )

            return HttpResponse("Registration successful. Please sign in.")

    return render(request, 'delivery/signin.html')

    
def open_signin(request):
    return render(request, 'delivery/signin.html')   


def signin(request):
    if request.method == "POST":
        username = request.POST.get('name')
        password = request.POST.get('password')

        try:
            user = Customer.objects.get(Name=username, Password=password)

            request.session['username'] = user.Name
            request.session['role'] = user.Role

            if user.Role == 'admin':
                return redirect('admin_home')

            else:
                jobs = JobNotification.objects.all()
                saved_job_ids = list(user.saved_jobs.values_list('job_id', flat=True))
                applied_job_ids = list(user.applied_jobs.values_list('job_id', flat=True))

                return render(request, 'delivery/jobseeker_home.html', {
                    'jobs': jobs,
                    'username': user.Name,
                    'saved_job_ids': saved_job_ids,
                    'applied_job_ids': applied_job_ids
                })

        except Customer.DoesNotExist:
            return HttpResponse("Please signup before signin")

    return render(request, 'delivery/signin.html')


def signout(request):
    request.session.flush()
    return redirect('open_signin')

def admin_home(request):
    if request.session.get('role') != 'admin':
        return redirect('open_signin')
    total_jobs = JobNotification.objects.count()
    total_applications = AppliedJob.objects.count()

    active_jobs = JobNotification.objects.filter(job_status='Active').count()

    return render(request, 'delivery/admin_home.html', {
        'total_jobs': total_jobs,
        'active_jobs': active_jobs,
        'total_applications': total_applications
    })

def admin_applications(request):
    if request.session.get('role') != 'admin':
        return redirect('open_signin')
    applications = AppliedJob.objects.select_related('customer', 'job').all().order_by('-applied_at')

    return render(request, 'delivery/admin_applications.html', {
        'applications': applications
    })

def open_add_job(request):
    if request.session.get('role') != 'admin':
        return redirect('open_signin')
    return redirect('add_job')

def add_job(request):
    if request.session.get('role') != 'admin':
        return redirect('open_signin')
    if request.method == 'POST':
    
        job_title = request.POST.get('job_title')
        company_name = request.POST.get('company_name')
        job_role = request.POST.get('job_role')
        job_location = request.POST.get('job_location')
        employment_type = request.POST.get('employment_type')
        number_of_openings = request.POST.get('number_of_openings') or 1
        salary_package = request.POST.get('salary_package')
        experience_required = request.POST.get('experience_required')
        application_deadline = request.POST.get('application_deadline') or None
        job_status = request.POST.get('job_status')
        required_skills = request.POST.get('required_skills')
        apply_link = request.POST.get('apply_link') or ''
        company_logo = request.POST.get('company_logo') or ''
        job_description = request.POST.get('job_description')

        try:
            Job.objects.get(company_name=company_name)
            return HttpResponse("Duplicate company Name!")
        except:
            Job.objects.create(
                job_title=job_title,
                company_name=company_name,
                job_role=job_role,
                job_location=job_location,
                employment_type=employment_type,
                number_of_openings=number_of_openings,
                salary_package=salary_package,
                experience_required=experience_required,
                application_deadline=application_deadline,
                job_status=job_status,
                required_skills=required_skills,
                apply_link=apply_link,
                company_logo=company_logo,
                job_description=job_description,
            )
        return HttpResponse("job notification added succesfully")

    return render(request, 'delivery/add_job.html')


def show_jobs(request):
    if request.session.get('role') != 'admin':
        return redirect('open_signin')
    jobs = Job.objects.all()
    return render(request, 'delivery/show_jobs.html', {'jobs': jobs})



def open_update_job(request, job_id):
    if request.session.get('role') != 'admin':
        return redirect('open_signin')
    try:
        job = Job.objects.get(id=job_id)
        return render(request, 'delivery/update_job.html', {'job': job})
    except Job.DoesNotExist:
        return HttpResponse("Job not found.")

def update_job(request, job_id):
    if request.session.get('role') != 'admin':
        return redirect('open_signin')
    try:
        job = Job.objects.get(id=job_id)
        if request.method == 'POST':
            job.job_title = request.POST.get('job_title')
            job.company_name = request.POST.get('company_name')
            job.job_role = request.POST.get('job_role')
            job.job_location = request.POST.get('job_location')
            job.employment_type = request.POST.get('employment_type')
            job.number_of_openings = request.POST.get('number_of_openings') or 1
            job.salary_package = request.POST.get('salary_package')
            job.experience_required = request.POST.get('experience_required')
            job.application_deadline = request.POST.get('application_deadline') or None
            job.job_status = request.POST.get('job_status')
            job.required_skills = request.POST.get('required_skills')
            job.apply_link = request.POST.get('apply_link') or ''
            job.company_logo = request.POST.get('company_logo') or ''
            job.job_description = request.POST.get('job_description')
            job.save()
            return redirect('show_jobs')
        return render(request, 'delivery/update_job.html', {'job': job})
    except Job.DoesNotExist:
        return HttpResponse("Job not found.")

def delete_job(request, job_id):
    if request.session.get('role') != 'admin':
        return redirect('open_signin')
    try:
        job = Job.objects.get(id=job_id)
        job.delete()
        return redirect('show_jobs')
    except Job.DoesNotExist:
        return HttpResponse("Job not found.")


def jobseeker_home(request, username):
    request.session['username'] = username
    jobs = JobNotification.objects.all()
    customer = Customer.objects.filter(Name=username).first()

    saved_job_ids = list(customer.saved_jobs.values_list('job_id', flat=True)) if customer else []

    applied_job_ids = list(customer.applied_jobs.values_list('job_id', flat=True)) if customer else []

    return render(request, 'delivery/jobseeker_home.html', {
        'jobs': jobs,
        'username': username,
        'saved_job_ids': saved_job_ids,
        'applied_job_ids': applied_job_ids
    })


def view_details(request, job_id):
    job = get_object_or_404(JobNotification, id=job_id)
    username = request.GET.get('username') or request.session.get('username')
    if not username:
        return redirect('open_signin')
    request.session['username'] = username
    customer = Customer.objects.filter(Name=username).first()
    is_saved = customer.saved_jobs.filter(job=job).exists() if customer else False
    return render(request, 'delivery/view_details.html', {
        'job': job,
        'username': username,
        'is_saved': is_saved
    })

def save_job(request, job_id, username):
    customer = Customer.objects.filter(Name=username).first()
    if not customer:
        return redirect('open_signin')
    job = get_object_or_404(JobNotification, id=job_id)
    SavedJob.objects.get_or_create(
        customer=customer,
        job=job
    )
    return redirect('saved_jobs', username=username)

def saved_jobs(request, username):
    customer = Customer.objects.filter(Name=username).first()
    if not customer:
        return redirect('open_signin')
    saved_entries = customer.saved_jobs.select_related('job').all()
    jobs = [entry.job for entry in saved_entries]
    return render(request, 'delivery/saved_jobs.html', {
        'jobs': jobs,
        'username': username
    })

def remove_saved_job(request, job_id, username):
    customer = Customer.objects.filter(Name=username).first()
    if not customer:
        return redirect('open_signin')
    SavedJob.objects.filter(customer=customer, job_id=job_id).delete()
    return redirect('saved_jobs', username=username)

def apply_job(request, job_id, username):
    customer = get_object_or_404(Customer, Name=username)
    job = get_object_or_404(JobNotification, id=job_id)

    if AppliedJob.objects.filter(customer=customer, job=job).exists():
        return HttpResponse("You have already applied for this job.")

    AppliedJob.objects.create(customer=customer, job=job)

    return redirect('application_history', username=username)


def application_history(request, username):
    customer = get_object_or_404(Customer, Name=username)
    applications = customer.applied_jobs.all()

    return render(request, 'delivery/applications.html', {
        'applications': applications,
        'username': username
    })
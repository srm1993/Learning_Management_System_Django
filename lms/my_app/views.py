from django.shortcuts import render, redirect
from my_app.models import user_master, branch, semester, video
from django.http import JsonResponse
from functools import wraps

# =======================
# 🔐 ROLE DECORATOR
# =======================
def role_required(role):
    def decorator(func):
        @wraps(func)
        def wrapper(request, *args, **kwargs):

            user_id = request.session.get('id')
            user_role = request.session.get('role_name')

            # ✅ Case 1: Not logged in
            if not user_id:
                request.session['next'] = request.path
                return redirect('/')   # login page

            # ❌ Case 2: Logged in but wrong role
            if user_role != role:
                # Redirect to correct dashboard
                if user_role == 'admin':
                    return redirect('/adminhome')
                elif user_role == 'teacher':
                    return redirect('/teacherhome')
                elif user_role == 'student':
                    return redirect('/studenthome')

            # ✅ Case 3: Correct role
            return func(request, *args, **kwargs)

        return wrapper
    return decorator


# =======================
# 🔑 LOGIN
# =======================
def login(request):

    # ✅ If already logged in → go to dashboard directly
    if request.session.get('id'):
        role = request.session.get('role_name')

        if role == 'admin':
            return redirect('/adminhome')
        elif role == 'teacher':
            return redirect('/teacherhome')
        elif role == 'student':
            return redirect('/studenthome')

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        obj = user_master.objects.filter(email=email, password=password).first()

        if not obj:
            return render(request, 'login.html', {'data': 'Invalid Email or Password'})

        if obj.status != 'active':
            return render(request, 'login.html', {'data': 'You Are Not Active'})

        # ✅ Set session
        request.session['id'] = obj.id
        request.session['role_name'] = obj.role_name

        # 🔁 Redirect to requested page (ONLY if role matches)
        next_url = request.session.get('next')

        if next_url:
            del request.session['next']

            # Prevent wrong-role redirect loop
            if obj.role_name in next_url:
                return redirect(next_url)

        # 🔀 Default dashboard redirect
        if obj.role_name == 'admin':
            return redirect('/adminhome')
        elif obj.role_name == 'teacher':
            return redirect('/teacherhome')
        elif obj.role_name == 'student':
            return redirect('/studenthome')

    return render(request, 'login.html')


# =======================
# 📝 REGISTER
# =======================
def register(request):
    if request.method == 'POST':
        user_master.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            mobile=request.POST.get('mobile'),
            password=request.POST.get('password'),
            role_name=request.POST.get('role_name')
        )
        return render(request, 'register.html', {'output': "Register successful"})
    
    return render(request, 'register.html')


# =======================
# 🚪 LOGOUT
# =======================
def logout(request):
    request.session.flush()
    return redirect('/')


# =======================
# 👑 ADMIN
# =======================
@role_required('admin')
def adminHome(request):
    return render(request, 'admindashboard.html')


@role_required('admin')
def viewuser(request):
    users = user_master.objects.exclude(role_name='admin')[::-1]
    return render(request, 'viewuser.html', {'users': users})


@role_required('admin')
def changeStatus(request, id):
    user = user_master.objects.get(id=id)
    user.status = 'inactive' if user.status == 'active' else 'active'
    user.save()
    return redirect('/viewuser')


@role_required('admin')
def addBranch(request):
    if request.method == 'POST':
        branch.objects.create(branchName=request.POST.get('branchName'))
        return render(request, 'addBranch.html', {'output': 'Branch added'})
    
    branches = branch.objects.all()[::-1]
    return render(request, 'addBranch.html', {'branches': branches})


@role_required('admin')
def addSemester(request):
    if request.method == 'POST':
        semester.objects.create(semesterName=request.POST.get('semesterName'))
        return render(request, 'addSemester.html', {'output': 'Semester added'})
    
    semesters = semester.objects.all()[::-1]
    return render(request, 'addSemester.html', {'semesters': semesters})


@role_required('admin')
def view_admin_profile(request):
    user = user_master.objects.get(id=request.session.get('id'))
    return render(request, "view_admin_profile.html", {'user': user})


@role_required('admin')
def admin_change_password(request):
    user = user_master.objects.get(id=request.session.get('id'))
    output = ""

    if request.method == "POST":
        old = request.POST.get('old_password')
        new = request.POST.get('new_password')
        confirm = request.POST.get('confirm_password')

        if user.password != old:
            output = "❌ Old password is incorrect"
        elif new != confirm:
            output = "❌ New passwords do not match"
        else:
            user.password = new
            user.save()
            output = "✅ Password changed successfully"

    return render(request, "admin_change_password.html", {'output': output})


# =======================
# 🎓 STUDENT
# =======================
@role_required('student')
def studentHome(request):
    return render(request, 'studentdashboard.html')


@role_required('student')
def view_videos(request):
    student = user_master.objects.get(id=request.session.get('id'))

    if not student.branch or not student.semester:
        return render(request, "view_videos.html", {
            'error': "⚠️ Branch and Semester not allotted"
        })

    videos = video.objects.filter(
        branch=student.branch,
        semester=student.semester
    )

    return render(request, "view_videos.html", {'videos': videos})


@role_required('student')
def view_profile(request):
    user = user_master.objects.get(id=request.session.get('id'))
    return render(request, "view_profile.html", {'user': user})


@role_required('student')
def change_password(request):
    user = user_master.objects.get(id=request.session.get('id'))
    output = ""

    if request.method == "POST":
        old = request.POST.get('old_password')
        new = request.POST.get('new_password')
        confirm = request.POST.get('confirm_password')

        if user.password != old:
            output = "❌ Old password is incorrect"
        elif new != confirm:
            output = "❌ New passwords do not match"
        else:
            user.password = new
            user.save()
            output = "✅ Password changed successfully"

    return render(request, "change_password.html", {'output': output})

@role_required('admin')
def deleteBranch(request, id):
    branch.objects.filter(id=id).delete()
    return redirect('/addBranch')
@role_required('admin')
def deleteSemester(request, id):
    semester.objects.filter(id=id).delete()
    return redirect('/addSemester')

# =======================
# 👨‍🏫 TEACHER
# =======================
@role_required('teacher')
def teacherHome(request):
    return render(request, 'teacherdashboard.html')


@role_required('teacher')
def assign_student(request):
    if request.method == 'POST':
        student = user_master.objects.get(id=request.POST.get("id"))
        student.branch_id = request.POST.get("branch")
        student.semester_id = request.POST.get("semester")
        student.save()

    return render(request, 'assign_student.html', {
        'students': user_master.objects.filter(role_name='student'),
        'branches': branch.objects.all(),
        'semesters': semester.objects.all()
    })


@role_required('teacher')
def upload_video(request):
    branches = branch.objects.all()
    semesters = semester.objects.all()

    if request.method == "POST":
        video.objects.create(
            title=request.POST.get("title"),
            video_file=request.FILES.get("video"),
            branch_id=request.POST.get("branch"),
            semester_id=request.POST.get("semester"),
            uploaded_by_id=request.session.get('id')
        )

        return render(request, 'upload_video.html', {
            'output': 'Video Uploaded',
            'branches': branches,
            'semesters': semesters
        })

    return render(request, 'upload_video.html', {
        'branches': branches,
        'semesters': semesters
    })


@role_required('teacher')
def all_videos(request):
    videos = video.objects.filter(uploaded_by_id=request.session.get('id'))
    return render(request, 'allVideos.html', {'videos': videos})


@role_required('teacher')
def deleteVideo(request, id):
    video.objects.filter(id=id).delete()
    return redirect('/allVideos')


@role_required('teacher')
def view_teacher_profile(request):
    user = user_master.objects.get(id=request.session.get('id'))
    return render(request, "view_admin_profile.html", {'user': user})


@role_required('teacher')
def teacher_change_password(request):
    user = user_master.objects.get(id=request.session.get('id'))
    output = ""

    if request.method == "POST":
        old = request.POST.get('old_password')
        new = request.POST.get('new_password')
        confirm = request.POST.get('confirm_password')

        if user.password != old:
            output = "❌ Old password is incorrect"
        elif new != confirm:
            output = "❌ New passwords do not match"
        else:
            user.password = new
            user.save()
            output = "✅ Password changed successfully"

    return render(request, "teacher_change_password.html", {'output': output})
from rest_framework.routers import DefaultRouter
from . import views

#getting the url request from the user and route the user to the appropriate views

#create a DefaultRouter class instance(obj)
router =  DefaultRouter()
#register Url endpoint to each view

router.register(r'departments',views.DepartmentViewSet)
router.register(r'students',views.StudentViewSet)
router.register(r'facultys',views.FacultyViewSet)
router.register(r'userdetails',views.UserDetailsViewSet)
router.register(r'users',views.UserViewSet)

#convert the urls to url patterns
urlpatterns = router.urls
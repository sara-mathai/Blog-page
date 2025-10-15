from django.shortcuts import render
from myapp.models import Blog
# Create your views here.


'''def project_home(request):
    return render(request, 'home.html', {})'''
def project_home(request):
    blog=Blog.objects.all()
    print(blog)
    context={
        'Blog':blog
    }
    return render(request, 'home.html', context)


def project_newpost(request):
    return render(request, 'newpost.html', {})

def project_show(request):
     title=request.POST.get('title')
     description=request.POST.get('description')
     
     print(title)
     print(description)
    
     blog=Blog(title=title,description=description)
     blog.save()


     
     return render(request,'newpost.html')

def displayblog(request):
     blog=Blog.objects.all()
     print(blog)
     context={
          'Blog':blog
     }
     return render(request,'displayblog.html',context)
    
def getblog(request, pk):
     print(pk)
     blog=Blog.objects.get(pk=pk)
     print(blog)
     context={
          'Blog':blog
     }
     return render(request,'getblogdetails.html',context)      


def blogdelete(request, pk):
    Blog.objects.filter(pk=pk).delete()
    blog = Blog.objects.all()
    context = {
        'Blog':blog
    }
    return render(request, 'home.html', context)

from django.shortcuts import render,redirect,get_list_or_404
from .models import Post,Comment
from django.http import Http404
from .forms import CommentForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.core.paginator import Paginator



# Create your views here.

def post_list(request):
     about_filter=request.GET.get('about','all')
     if about_filter=='all':
         posts=Post.objects.filter(status='pub')
     else:
          posts=Post.objects.filter(status='pub',about=about_filter.upper())

     paginator=Paginator(posts,3)
     page_number=request.GET.get('page')
     page_obj=paginator.get_page(page_number)

     if request.headers.get('x-requested-with') =='XMLHttpRequest':
         posts_data=[]
         for post in page_obj:
             posts_data.append({
               'id':post.id,
               'title':post.title,
               'author':post.author.username,
               'about':post.about,
               'image_url':post.image.url,})

         return JsonResponse({'posts':posts_data,'has_next':page_obj.has_next()})
     topics=['all','HTML','CSS','PYTHON','DJANGO','C++','C#','JAVA']
     return render(request,'blog/index.html',{'posts':page_obj,'about_filter':about_filter,'topics':topics})


def post_detail(request,post_id):
     try:
         post=Post.objects.get(id=post_id)
         comments =Comment.objects.filter(post=post)
         form=None
         post.views+=1
         post.save()
     except Post.DoesNotExist:
          return render(request,'blog/404.html',status=404)
     if request.method=='POST':
        if request.user.is_authenticated:
            form=CommentForm(request.POST)
            if form.is_valid():
               comment=form.save(commit=False)
               comment.post=post
               comment.author=request.user
               comment.save()
               return redirect('detail',post_id=post.id)
        else:
            return redirect('login')
     else:
        form=CommentForm()
        return render(request,'blog/detail.html',{'post':post,'comments':comments,'form':form})


@csrf_exempt
def edit_comment(request,comment_id):
     if not request.user.is_authenticated:
          return JsonResponse({'error':'You must be logged in to post a comment.'},status=403)

     try:
         comment=Comment.objects.get(id=comment_id,author=request.user)
     except Comment.DoesNotExist:
          return JsonResponse({'error':'There are no comments yet.'},status=404)

     if request.method=='POST':
          form=CommentForm(request.POST,instance=comment)
          if form.is_valid():
               form.save()
               return JsonResponse({'message':'comment edited successfully','new_text':comment.text})
          return JsonResponse({'error':'Invalid input data'},status=400)
     return JsonResponse({'error':'invalid request'},status=400)



@csrf_exempt
def delete_comment(request,comment_id):
     if not request.user.is_authenticated:
          return JsonResponse({'error':'You must be logged in to post a comment.'},status=403)

     try:
         comment=Comment.objects.get(id=comment_id,author=request.user)
         comment.delete()
         return JsonResponse({'message':'Comment deleted successfully','new_text':comment.text})
     except Comment.DoesNotExist:
          return JsonResponse({'error':'There are no comments yet.'},status=404)


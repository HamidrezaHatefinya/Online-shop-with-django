from django.shortcuts import render, get_object_or_404 ,redirect
from django.views import View
from products.models import Product , Category
from . import tasks
from django.contrib import messages
from utils import IsAdminUserMixin
from orders.forms import CartAddForm
import datetime
from orders.models import Coupon
from django.core.paginator import Paginator
from django.urls import reverse



#changed
class HomeView(View):
    def get(self, request):
        now = datetime.datetime.now()
        popular_products = Product.objects.filter(is_popular=True, available=True)
        active_coupon = Coupon.objects.filter(
            valid_from__lte=now,
            valid_to__gte=now,
            active=True
        ).first()
        return render(request, 'home/index.html', {'active_coupon':active_coupon, 'popular_products': popular_products} )



class ProductDetailView(View):
    def get(self, request, slug):
        product = get_object_or_404(Product, slug=slug)
        form = CartAddForm()
        return render(request, "home/detail.html", {'product':product, 'form':form})



class BucketHomeView(IsAdminUserMixin,View ):
    def get(self, request):
        objects = tasks.get_all_bucket_objects(self)
        return render(request, "home/bucket.html", {'objects':objects})



#TODO: celery
#tasks.delete_object_task.delay(key)
class DeleteBucketObjectView(IsAdminUserMixin,View):
    def get(self, request, key):
        tasks.delete_object_task(key)
        messages.success(request, 'your object will be deleted soon.', 'info')
        return redirect("home:bucket")



#TODO: celery
#tasks.download_object_task.delay(key)
class DownloadBucketObjectView(IsAdminUserMixin ,View):
    def get(self, request, key):
        tasks.download_object_task(key)
        messages.success(request, 'your object will be downloaded soon.', 'info')
        return redirect("home:bucket")





class AllProductsView(View):
    def get(self, request, category_slug=None):
        query = request.GET.get('q', '')
        min_price = request.GET.get('min_price')
        max_price = request.GET.get('max_price')
        sort = request.GET.get('sort', 'newest')

        products = Product.objects.filter(available=True)
        categories = Category.objects.filter(is_sub=False)

        category = None
        if category_slug:
            category = get_object_or_404(Category, slug=category_slug)
            products = products.filter(category=category)

        if query:
            products = products.filter(name__icontains=query)

        if min_price:
            products = products.filter(price__gte=min_price)
        if max_price:
            products = products.filter(price__lte=max_price)

        sort_map = {
            'newest': '-created',
            'cheap': 'price',
            'expensive': '-price',
            'popular': '-is_popular',
        }
        products = products.order_by(sort_map.get(sort, '-created'))

        total_count = products.count()

        paginator = Paginator(products, 24)
        page_number = request.GET.get('page', 1)
        page_obj = paginator.get_page(page_number)

        if category_slug:
            base_url = reverse('home:category_filter', kwargs={'category_slug': category_slug})
        else:
            base_url = reverse('home:all_products')

        context = {
            'products': page_obj,
            'categories': categories,
            'query': query,
            'category_slug': category_slug,
            'category': category,
            'sort': sort,
            'total_count': total_count,
            'min_price': min_price or '',
            'max_price': max_price or '',
            'base_url': base_url,
        }
        return render(request, 'home/all_products.html', context)
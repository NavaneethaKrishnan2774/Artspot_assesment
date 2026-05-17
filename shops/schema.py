import graphene
from graphene_django import DjangoObjectType
from .models import Shop

class ShopType(DjangoObjectType):
    class Meta:
        model = Shop
        fields = ('id', 'name', 'email', 'phone', 'address', 'created_at', 'updated_at')

class CreateShop(graphene.Mutation):
    class Arguments:
        name = graphene.String(required=True)
        email = graphene.List(graphene.String, required=True)
        phone = graphene.List(graphene.String, required=True)
        address = graphene.String(required=True)
    
    shop = graphene.Field(ShopType)
    success = graphene.Boolean()
    message = graphene.String()
    
    def mutate(self, info, name, email, phone, address):
        if Shop.objects.filter(name=name).exists():
            return CreateShop(success=False, message='Shop already exists')
        
        shop = Shop.objects.create(
            name=name,
            email=email,
            phone=phone,
            address=address
        )
        return CreateShop(shop=shop, success=True, message='Shop created successfully')

class UpdateShop(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        name = graphene.String()
        email = graphene.List(graphene.String)
        phone = graphene.List(graphene.String)
        address = graphene.String()
    
    shop = graphene.Field(ShopType)
    success = graphene.Boolean()
    message = graphene.String()
    
    def mutate(self, info, id, name=None, email=None, phone=None, address=None):
        try:
            shop = Shop.objects.get(pk=id)
            if name:
                shop.name = name
            if email:
                shop.email = email
            if phone:
                shop.phone = phone
            if address:
                shop.address = address
            shop.save()
            return UpdateShop(shop=shop, success=True, message='Shop updated successfully')
        except Shop.DoesNotExist:
            return UpdateShop(success=False, message='Shop not found')

class DeleteShop(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
    
    success = graphene.Boolean()
    message = graphene.String()
    
    def mutate(self, info, id):
        try:
            shop = Shop.objects.get(pk=id)
            shop.delete()
            return DeleteShop(success=True, message='Shop deleted successfully')
        except Shop.DoesNotExist:
            return DeleteShop(success=False, message='Shop not found')

class Query(graphene.ObjectType):
    all_shops = graphene.List(ShopType)
    shop_by_id = graphene.Field(ShopType, id=graphene.ID(required=True))
    
    def resolve_all_shops(self, info):
        return Shop.objects.all()
    
    def resolve_shop_by_id(self, info, id):
        try:
            return Shop.objects.get(pk=id)
        except Shop.DoesNotExist:
            return None

class Mutation(graphene.ObjectType):
    create_shop = CreateShop.Field()
    update_shop = UpdateShop.Field()
    delete_shop = DeleteShop.Field()

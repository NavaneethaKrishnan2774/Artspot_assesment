import graphene
from graphene_django import DjangoObjectType
from .models import Shop

class ShopType(DjangoObjectType):
    class Meta:
        model = Shop
        fields = ('id', 'name', 'email', 'phone', 'address', 'created_at', 'updated_at')
    
    email_count = graphene.Int()
    phone_count = graphene.Int()
    
    def resolve_email_count(self, info):
        return len(self.email) if self.email else 0
    
    def resolve_phone_count(self, info):
        return len(self.phone) if self.phone else 0

class ShopInput(graphene.InputObjectType):
    name = graphene.String(required=True)
    email = graphene.List(graphene.String, required=True)
    phone = graphene.List(graphene.String, required=True)
    address = graphene.String(required=True)

class ShopUpdateInput(graphene.InputObjectType):
    name = graphene.String()
    email = graphene.List(graphene.String)
    phone = graphene.List(graphene.String)
    address = graphene.String()
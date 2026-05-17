import graphene
from graphene_django import DjangoObjectType
from .models import Shop
from .types import ShopType, ShopInput, ShopUpdateInput
from .validators import validate_email_array, validate_phone_array, validate_shop_name
from django.core.exceptions import ValidationError
from django.db import IntegrityError

class CreateShop(graphene.Mutation):
    class Arguments:
        input_data = ShopInput(required=True)
    
    shop = graphene.Field(ShopType)
    success = graphene.Boolean()
    message = graphene.String()
    
    def mutate(self, info, input_data):
        try:
            # Validate data
            name = validate_shop_name(input_data.name)
            emails = validate_email_array(input_data.email)
            phones = validate_phone_array(input_data.phone)
            address = input_data.address.strip()
            
            # Check if shop exists
            if Shop.objects.filter(name=name).exists():
                return CreateShop(
                    success=False,
                    message=f'Shop with name "{name}" already exists'
                )
            
            # Create shop
            shop = Shop.objects.create(
                name=name,
                email=emails,
                phone=phones,
                address=address
            )
            
            return CreateShop(
                shop=shop,
                success=True,
                message='Shop created successfully'
            )
        
        except ValidationError as e:
            return CreateShop(
                success=False,
                message=str(e)
            )
        except Exception as e:
            return CreateShop(
                success=False,
                message=f'Error creating shop: {str(e)}'
            )

class UpdateShop(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        input_data = ShopUpdateInput(required=True)
    
    shop = graphene.Field(ShopType)
    success = graphene.Boolean()
    message = graphene.String()
    
    def mutate(self, info, id, input_data):
        try:
            shop = Shop.objects.get(pk=id)
            
            # Update fields if provided
            if input_data.name:
                name = validate_shop_name(input_data.name)
                if Shop.objects.exclude(pk=id).filter(name=name).exists():
                    return UpdateShop(
                        success=False,
                        message=f'Shop with name "{name}" already exists'
                    )
                shop.name = name
            
            if input_data.email:
                shop.email = validate_email_array(input_data.email)
            
            if input_data.phone:
                shop.phone = validate_phone_array(input_data.phone)
            
            if input_data.address:
                shop.address = input_data.address.strip()
            
            shop.save()
            
            return UpdateShop(
                shop=shop,
                success=True,
                message='Shop updated successfully'
            )
        
        except Shop.DoesNotExist:
            return UpdateShop(
                success=False,
                message=f'Shop with id {id} not found'
            )
        except ValidationError as e:
            return UpdateShop(
                success=False,
                message=str(e)
            )
        except Exception as e:
            return UpdateShop(
                success=False,
                message=f'Error updating shop: {str(e)}'
            )

class DeleteShop(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
    
    success = graphene.Boolean()
    message = graphene.String()
    
    def mutate(self, info, id):
        try:
            shop = Shop.objects.get(pk=id)
            shop_name = shop.name
            shop.delete()
            
            return DeleteShop(
                success=True,
                message=f'Shop "{shop_name}" deleted successfully'
            )
        
        except Shop.DoesNotExist:
            return DeleteShop(
                success=False,
                message=f'Shop with id {id} not found'
            )
        except Exception as e:
            return DeleteShop(
                success=False,
                message=f'Error deleting shop: {str(e)}'
            )
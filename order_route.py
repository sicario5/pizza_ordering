from fastapi import APIRouter,Depends , status
from fastapi_jwt_auth import AuthJWT
from fastapi.exceptions import HTTPException
from sqlalchemy.orm import Session
from pizza_database import get_db
from pizza_database_model import Users , Orders
from schemas import OrderModel , OrderStatusModel
from fastapi.encoders import jsonable_encoder

order_router=APIRouter(
    prefix='/orders',
    tags=['orders']
)



# access token is use for so that all things happen after you login

@order_router.get('/access')
def hello(Authorize:AuthJWT=Depends()):

    """
        ## A hello world checking access token

    """
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID TOKEN"
        ) 
    return {"message": "hello this is valid access token"}

@order_router.post('/orders',status_code=status.HTTP_201_CREATED)
def  place_order(order:OrderModel, db: Session = Depends(get_db),Authorize:AuthJWT=Depends()):

    """
        ## Placin an Pizza Order
        reuire :-
        -pizza_size=String,
        -quantity=Integer,
        -user_id=FK 


    """

    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID TOKEN"
        )
    current_user=str(Authorize.get_jwt_subject())

    user=db.query(Users).filter(Users.username==current_user).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    new_order=Orders(
        pizza_size=order.pizza_size,
        quantity=order.quantity,
        user_id=user.id 
    )

    new_order.user=user
    db.add(new_order)
    db.commit()

    response={
    "pizza_size": new_order.pizza_size,
    "quantity": new_order.quantity,
    "id": new_order.id,
    "order_status": new_order.order_status


    }

    return jsonable_encoder(response)

@order_router.get('/allorder',status_code=status.HTTP_201_CREATED)
def all_orders(db: Session = Depends(get_db),Authorize:AuthJWT=Depends()):

    """
        ## List of all placed orders
        reuire :-
        user should be staff and is_staff should be active 


    """

    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID TOKEN"
        )
    current_user = Authorize.get_jwt_subject()
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid user token"
        )
    
    user=db.query(Users).filter(Users.username==current_user).first()
    #print(current_user)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    if user.is_staff:
        orders=db.query(Orders).all()
        return jsonable_encoder(orders)
    
    raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="you are not a staff"
        )

@order_router.get('/order/{id}',status_code=status.HTTP_201_CREATED)
def get_order_id(id:int,db: Session = Depends(get_db),Authorize:AuthJWT=Depends()):

    """
        ## Getting order by order_id
        reuire :-
        user should be staff and is_staff should be active  


    """

    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID TOKEN"
        )
    current_user = Authorize.get_jwt_subject()
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid user token"
        )
    user=db.query(Users).filter(Users.username==current_user).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    if user.is_staff:
        order=db.query(Orders).filter(Orders.id==id).first()
        return jsonable_encoder(order)
    
    raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="you are not a staff so that you cant get user data"
        )

@order_router.get('/user/orders',status_code=status.HTTP_201_CREATED)
def get_user_order(db: Session = Depends(get_db),Authorize:AuthJWT=Depends()):
    
    """
        ## Getting order by current user
        
        getting a list of all orders placed by user


    """


    
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID TOKEN"
        )
    current_user = Authorize.get_jwt_subject()
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid user token"
        )
    user=db.query(Users).filter(Users.username==current_user).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return jsonable_encoder(user.orders) #foreign key order
    

@order_router.get('/user/orders/{id}',status_code=status.HTTP_201_CREATED)
def get_user_order(id:int,db: Session = Depends(get_db),Authorize:AuthJWT=Depends()):
    
    """
        ## Getting order by current user on particular id
        getting a order placed by current user on order_id 
         


    """

    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID TOKEN"
        )
    current_user = Authorize.get_jwt_subject()
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid user token"
        )
    user=db.query(Users).filter(Users.username==current_user).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    order=user.orders #foreign key order
    for i in order:
        if i.id==id:
            return jsonable_encoder(i)
            # return OrderModel(
            #     id=i.id,
            #     quantity=i.quantity,
            #     pizza_size=i.pizza_size.code,
            #     order_status=i.order_status.code,
            #     user_id=i.user_id
            # )
            #@order_router.get('/user/orders/{id}',response_model=OrderModel,status_code=status.HTTP_201_CREATED)
        
    raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="not find that particular order"
        )

@order_router.put('/order/update/{id}',status_code=status.HTTP_201_CREATED)
def get_order_id(id:int,order_up:OrderModel,db: Session = Depends(get_db),Authorize:AuthJWT=Depends()):
    
    """
        ## updating order 
        updats an order and reuired fields:
        pizza_size=String,
        -quantity=Integer

         


    """

    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID TOKEN"
        )
    current_user = Authorize.get_jwt_subject()
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid user token"
        )
    order=db.query(Orders).filter(Orders.id==id).first()
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="order not found"
        )
    order.quantity=order_up.quantity
    order.pizza_size=order_up.pizza_size

    db.commit()
    response={
            "id":order.id,
    "quantity": order.quantity,
    "pizza_size": order.pizza_size,
    "order_status": order.order_status
}

    return jsonable_encoder(response)


@order_router.patch('/order/update/{id}',status_code=status.HTTP_201_CREATED)
def update_od_status(id:int,order_up:OrderModel,db: Session = Depends(get_db),Authorize:AuthJWT=Depends()):
    
    """
        ## updating an order's status
        updats an order's status and reuired fields:
        order_status in str format

         


    """
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID TOKEN"
        )
    current_user = Authorize.get_jwt_subject()
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid user token"
        )
    user=db.query(Users).filter(Users.username==current_user).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="order not found"
        )
    if user.is_staff:
        order_st=db.query(Orders).filter(Orders.id==id).first()

        order_st.order_status=order_up.order_status
        db.commit()
        response={
            "id":order_st.id,
    "quantity": order_st.quantity,
    "pizza_size": order_st.pizza_size,
    "order_status": order_st.order_status
}

        return jsonable_encoder(response)
    
@order_router.delete('/order/delete/{id}',status_code=status.HTTP_204_NO_CONTENT)
def del_order(id:int,db: Session = Depends(get_db),Authorize:AuthJWT=Depends()):
    
    """
        ## delete an order
        deletes order by its id

         


    """
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID TOKEN"
        )
    order_del=db.query(Orders).filter(Orders.id==id).first()
    if order_del is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="order not found"
        )
    db.delete(order_del)
    db.commit()
    return jsonable_encoder(order_del)
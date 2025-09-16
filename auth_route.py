from fastapi import APIRouter, status, Depends
from pizza_database import get_db
from schemas import SignUpModel,LoginModel
import pizza_database_model
from fastapi.exceptions import HTTPException 
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.orm import Session
from fastapi_jwt_auth import AuthJWT
from fastapi.encoders import jsonable_encoder


auth_router = APIRouter(
    prefix='/auth',
    tags=['auth']
)

# access tokens
@auth_router.get('/access')
def hello(Authorize:AuthJWT=Depends()):
    
    """
        ## hello from user 
        check login token valid

         


    """
    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID TOKEN"
        ) 
    return {"message": "hello world from auth"}

# SIGNUP routes

@auth_router.post('/signup', response_model=SignUpModel,
                  status_code=status.HTTP_201_CREATED
            )
def signup(user: SignUpModel, db: Session = Depends(get_db)):

    
    """
        ## sign up in pizza app
        getting login credintial and generate pass word by hash
        '''
            
                "username": str,
                "email": str,
                "password": str,  # Fixed spelling
                "is_staff": bool,
                "is_active": bool
            
        '''

         


    """
    db_email = db.query(pizza_database_model.Users).filter(
        pizza_database_model.Users.email == user.email).first()
    if db_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with the email already exists"
        )
    
    db_username = db.query(pizza_database_model.Users).filter(
        pizza_database_model.Users.username == user.username).first()

    if db_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with the username already exists"
        )
    
    new_user = pizza_database_model.Users(
        username=user.username,
        email=user.email,
        password=generate_password_hash(user.password),
        is_active=user.is_active,
        is_staff=user.is_staff
    )

    db.add(new_user)
    db.commit()
    
    return new_user

#login routes

@auth_router.post('/login',status_code=200)
def login(user:LoginModel, db: Session = Depends(get_db),Authorize:AuthJWT=Depends()):
    
    """
        ## login 
        using sign up credntial and generate access token and refersh token
        '''
            "username": str,
            "password": str
        '''

         


    """
    db_user=db.query(pizza_database_model.Users).filter(
        pizza_database_model.Users.username == user.username).first()
    
    if db_user and check_password_hash(db_user.password, user.password):
        access_token=Authorize.create_access_token(subject=db_user.username)
        refresh_token=Authorize.create_refresh_token(subject=db_user.username)

        response={
            "access": access_token,
            "refresh": refresh_token
        }

        return jsonable_encoder(response)
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
            detail="INVALID USERNAME OR PASSWORD"
        )


#refresh token

@auth_router.get('/refresh')
def refresh_token_route(Authorize: AuthJWT = Depends()):

    """
            ## create a fresh token
            this create a fresh token and it reqires refresh token
    """

    try:
        Authorize.jwt_refresh_token_required()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="INVALID REFRESH TOKEN"
        )
    
    current_user = str(Authorize.get_jwt_subject())
    
    if not isinstance(current_user, (str, int)):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid token subject"
        )

    new_access_token = Authorize.create_access_token(subject=current_user)

    return jsonable_encoder({"access": new_access_token})

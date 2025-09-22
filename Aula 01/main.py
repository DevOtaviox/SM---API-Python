from fastapi import FastAPI,HTTPException,Response

app = FastAPI()

users_list = []

@app.get("/users")
async def get_all_users():
    if len(users_list) == 0:
        return Response(
        "Not Content", 
        status_code = 204
        )
    
    return users_list

@app.get("/user/{id}")
async def get_user_by_id(id:int):
    try:
        return users_list(id)
    except:
        raise HTTPException(404,"User Not Found")

#receber um usuario e cadastrar na lista
@app.post("/users/{nome}")
async def adicionar_usuario(nome:str):
    users_list.append(nome)
    return Response(
        "Usuario adicionado com sucesso!",
        status_code = 201
    )


@app.put("/users/{nome}")
async def atualizar_usuario(nome:str):
    pass



@app.delete("/users/{id}")
async def deletar_usuario(id:int):
    users_list.pop(id)
    Response (200, "Usuario deletado com suceso")

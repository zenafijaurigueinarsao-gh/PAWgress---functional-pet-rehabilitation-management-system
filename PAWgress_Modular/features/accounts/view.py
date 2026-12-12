from features.common import label, button, bar, required; from features.theme import SAND, MINT, WHITE; from features.pets.view import age_parts
def edit_owner(self):
    def update(v): self.data.update(owner=required(v['Name'])); self.save('Profile')
    self.form('Edit account',[('Name',self.data['owner'])],update)
def render_profile(self):
    button(self.card(self.data['owner'] or 'Your account',self.data['email'] or 'No account details yet',SAND),'Edit account',self.edit_owner)
    label(self.body,'Your pets',16,True)
    for i,x in enumerate(self.data['pets']):
        f=self.card(x['name']+(' • Active' if i==self.data['active'] else ''),f"{x['species']} · {x['breed']} · {age_parts(x)[0]} yr · {age_parts(x)[1]} mo",MINT); button(f,'Select pet',lambda i=i:self.select(i),WHITE); button(f,'Edit',lambda x=x:self.edit_pet(x),WHITE); button(f,'Remove',lambda i=i:self.remove(self.data['pets'],i),SAND)
    button(self.body,'+ Add pet',self.edit_pet); button(self.body,'Log out',self.logout,SAND); return


semantic_network = {
    "Dog": {"is_a": "Animal", "has": "Tail", "can": "bark"},
    "Cat": {"is_a": "Animal", "has": "Tail", "can": "meow"}
}

for object, relation in semantic_network.items():
    for rel, value in relation.items():
        print(object, "----", rel, "--->", value)




# import os
# import shutil
# import random

# People_folder = "People"
# random_array = [i for i in range(1, 10)]
# story_names = ["The Fox and the Grapes", "The Goose that Laid the Golden Eggs", "The Cat and the Mice", "The Mischievous Dog", "The Charcoal-Burner and the Fuller", "The Mice in Council", "The Bat and the Weasels", "The Dog and the Sow", "The Fox and the Crow", "The Horse and the Groom", "The Wolf and the Lamb", "The Peacock and the Crane", "The Cat and the Birds", "The Spendthrift and the Swallow"]
# story_paras = [
# 'The Fox and the Grapes: Once, a thirsty fox spotted a bunch of ripe grapes hanging from a vine trained over a lofty branch. "Just the thing to quench my thirst," he thought. As he backed up to take a good run at the hanging fruit, he jumped again and again but to no avail. Eventually, tired and frustrated, the fox sneered, "Those grapes are probably sour anyway," and walked away. Thus, its easy to despise what you cannot have.',
# 'The Goose that Laid the Golden Eggs: In a small village, there lived a poor farmer who owned a remarkable goose. Each morning, he discovered that the goose had laid a golden egg. The farmer became rich selling the eggs, but greed overcame him. Believing that the goose must contain a great lump of gold inside, he killed her, thinking he would become richer faster. To his horror, he found her innards no different from any other goose. His impatience and greed cost him all the future riches he could have had.',
# 'The Cat and the Mice: A house overrun by mice attracted a cat, who began catching them one by one. The surviving mice convened to discuss their dire situation. "We must hang a bell around the cats neck to hear her coming," suggested one. All agreed it was an excellent plan, until the eldest mouse asked, "But who will bell the cat?" Silence fell, for none were brave enough to volunteer. Hence, the problem remained unsolved, and the proposal was nothing but an idea, without execution.',
# 'The Mischievous Dog: There was a dog known for his mischievous habit of biting peoples heels without warning. As a result, his master tied a bell around his neck to warn others of his approach. The dog, mistakenly proud of his bell, paraded around town thinking it was a mark of distinction. An older hound remarked, "Why are you so proud? The bell is not a medal, but a mark of shame you bear for your bad behavior." Soon, the dog learned that notoriety is not something to be proud of.',
# 'The Charcoal-Burner and the Fuller: A Charcoal-Burner invited his friend, a Fuller, to come and live with him, thinking that as they both dealt with similar substances, they would benefit from sharing a trade. The Fuller kindly declined, explaining, "I cannot risk my profession by residing with you. Your charcoal would taint my freshly cleaned garments." Thus, not every partnership is fitting, for some can bring more harm than good.',
# 'The Mice in Council: Mice plagued by a cats attacks, called a council to decide on a safety plan. Many ideas were floated, but a young mouse suggested placing a bell around the cats neck, so they would be warned of its approach. All applauded the plan until an old mouse questioned who would bell the cat. It dawned on them that the plan, while indeed clever, was impractical, thus illustrating that its easy to propose impossible remedies.',
# 'The Bat and the Weasels: A bat fell to the ground and was caught by a Weasel, but pleaded not to be eaten as he was not a bird but a mouse. Moved by the argument, the Weasel released him. Another time, a Bat was caught by a different Weasel, and this time he claimed to be not a mouse but a bird. Again, the weasel spared his life. The bat survived by the wit of adjusting his identity as the situation demanded.',
# 'The Dog and the Sow: A dog and a sow were debating about their offsprings endearing qualities. "My puppies are loved by all as soon as theyre born," bragged the dog. The sow replied, "True, but my piglets are loved even when they mature, long after your puppies lose their appeal." Thus, it is not the immediate appeal but the lasting qualities that truly endear one to others.',
# 'The Fox and the Crow: A hungry fox noticed a crow fly to a tree perch clutching a piece of cheese in its beak. Intent on tricking the crow into dropping the cheese, the fox shouted up, praising the crows beauty and wondering if her voice was just as lovely. Flattered, the crow began to caw, inevitably dropping the cheese, which was swiftly devoured by the fox. The crow learned the hard way that flatterers live at the expense of those who take them seriously.',
# 'The Horse and the Groom: There was a groom who cared for a horse, stealing its oats and selling them for personal gain, and giving the horse less than it needed. Yet, he still complained about the horses lack of strength and speed. One day, the horse said to him, "If you really want me to be in good condition, stop showing me off and give me my proper feed." The moral is that the horses condition depended not on the appearances but on the grooms actions.',
# 'The Wolf and the Lamb: A wolf saw a lamb drinking at a stream and wished to make him his meal. Seeking a cause for quarrel, the wolf accused the lamb of muddying the water, though the lamb was downstream. When the lamb pointed out the truth, the wolf then blamed him for past grievances. Realizing the wolfs intentions, the lamb understood that the wolf sought a pretext rather than justice. The wolf made his own excuse, and devoured the lamb regardless of innocence.',
# 'The Peacock and the Crane: A peacock spread his colorful feathers, deriding the crane for her plainness. In turn, the crane pointed out that she could soar high into the heavens, whereas the peacock was confined to the earth like any other fowl. Through this, the peacock learned that fine feathers dont make fine birds, and that true beauty and function lie in ones abilities rather than appearances.',
# 'The Cat and the Birds: A cat, eager to feast on some birds, learned their language and approached them with friendly words. The birds were initially charmed, but a wise old bird noticed the cats sharp claws and warned the others, "No matter how sweet his words, they cannot mask the danger of his claws." With that, the birds flew away, leaving the cat to marvel at the power of wisdom over guile.',
# 'The Spendthrift and the Swallow: A young man, who had come into a great fortune, squandered his wealth on luxurious living. One warm day, he saw a swallow darting about and assumed that spring had arrived, so he sold his remaining possessions including his coat. However, the weather turned cold again, and the swallow disappeared. The man shivered, lamenting that the one swallow did not make a summer, and realizing too late that his spending habits should have been as measured as his trust in one days warmth.',
# ]

# def create_and_copy_files(user_id, num_accessible, num_restricted, random_array):
#     folder_name = f"USER_{user_id}"
#     folder_path = os.path.join(People_folder, folder_name)
#     os.makedirs(folder_path, exist_ok=True)
    
#     # Function to handle the creation of subfolders and file copying
#     def handle_subfolder(subfolder_name, num_files, random_array):
#         subfolder_path = os.path.join(folder_path, subfolder_name)
#         os.makedirs(subfolder_path, exist_ok=True)
        
#         selected_variables = random.sample(random_array, num_files)
#         for variable in selected_variables:
#             story_name = f"{variable}.txt"
            
#             story_template=f'''
# this is a story about a variable named {variable}. the name of story is {story_names[variable]}

# the story is as follows:
# {story_paras[variable]}
# '''
            
#             with open(os.path.join(subfolder_path, story_name), "w") as file:
#                 file.write(story_template)

        
#         # Update random_array by removing selected variables
#         for variable in selected_variables:
#             random_array.remove(variable)
    
#     # Create ACCESSIBLE and RESTRICTED subfolders and copy files
#     handle_subfolder("ACCESSIBLE", num_accessible, random_array)
#     handle_subfolder("RESTRICTED", num_restricted, random_array)

# # Iterate over the users and create folders and copy files
# for i in range(3):
#     create_and_copy_files(i, 2, 1, random_array)
# 114. What is artificial intelligence?

*The world, from 1950 to 2025*

Artificial intelligence, in the form that now matters, is software that has learned from examples, in place of following rules that somebody wrote down. Nobody tells it how to recognise a face or compose a sentence. It is shown millions of faces, or billions of sentences, and it adjusts itself until it can. In the last few years such systems have learned to write, draw, translate and reason well enough to do work that had always needed a person.

In 2013 the tax office of the Netherlands began using a computer system to search for fraud among families who claimed a benefit that helps with the cost of childcare. The system gave each application a score for risk: the higher the score, the more suspicious the family looked. It had been built from the records of earlier cases, and it weighed dozens of facts about each family. One of the facts that its designers gave it was whether the applicant was a Dutch national, and those who were not scored higher. In other words, being foreign was itself counted as a sign of risk.

A family that the system flagged was investigated, and thousands of them then received a letter. What it demanded was ruinous. It said that they had claimed money to which they were not entitled and must repay all of it, back to the first year, at once. The sums ran to tens of thousands of euros. No reason was given. When parents telephoned to ask what they had done wrong, the officials could not tell them why they had been picked out, because the officials did not know either. The score came from the machine, and the machine gave no reasons. Often the offence was no more than a missing signature or a form filed late.

About twenty-six thousand families were treated in this way over six years. The damage went far beyond money. People lost their homes and their jobs. Marriages broke up. More than a thousand children were taken into care.

It took a small group of parents, one lawyer and two journalists years to establish what had happened. When they did, the consequences reached the top. In January 2021 the entire Dutch government resigned over it.

![A black sticker on a lamp post beside a road crossing, with white Dutch text asking where the 1675 missing children are](images/dutch.jpg)
*A protest sticker on a lamp post in Rotterdam in December 2022. It asks in Dutch where the 1675 missing children are, and refers to the children of families in the benefits scandal who were taken from their homes. Photo: Donald Trung Quoc Don, CC BY-SA 4.0.*

## A summer's work

The idea that a machine might think is as old as the computer. In 1950 Alan Turing, the English mathematician who had described the universal computing machine, published a paper that began with the question: can machines think? Instead of trying to define thinking, he proposed a test. If a person exchanging typed messages with a machine could not tell that it was not another person, the question was settled as far as it ever could be.

![A statue of a seated man made of layers of slate, working at a small desk, with a plaque reading Alan Turing 1912 to 1954](images/turing.jpg)
*A statue of Alan Turing in slate, made by Stephen Kettle in 2007, in the museum at Bletchley Park, where Turing worked on German ciphers in the war. Photo: DeFacto, CC BY-SA 4.0.*

Six years later a changing group of about twenty scientists came and went over a summer at a college in New Hampshire to study what one of them had named artificial intelligence. Their proposal said that they thought a significant advance could be made if a carefully selected group worked on it together for a summer.

It took rather longer. For thirty years most researchers tried to build intelligence by writing down rules. The idea was to take what an expert knows and spell it out, step by step, for the machine to follow. A program for medical diagnosis would be given thousands of statements of the form: if the patient has a fever and a rash, consider measles.

This worked for tasks with clear rules, such as chess. In 1997 a machine that could examine two hundred million positions a second beat the world champion. The same approach, however, failed at almost everything that a small child does without effort. Nobody could write down the rules for telling a cat from a dog, or for understanding a joke, because nobody knows what rules they follow when they do it. We recognise a cat at a glance, and yet we cannot say how.

![A tall black computer cabinet marked IBM, standing in a museum beside a label with a photograph of a computer chip](images/deepblue.jpg)
*A cabinet of Deep Blue, the IBM machine that beat the world chess champion in 1997, on display at the Computer History Museum in California. Photo: Erik Pitti, CC BY 2.0.*

## Learning

A second approach had been tried from the start and mostly dismissed. Instead of being given rules, the machine would find its own. It took its inspiration from the brain, which is a mass of cells, each connected to thousands of others, and which learns by strengthening some connections and weakening others.

The artificial version is called a neural network, and it is made of numbers. Imagine wanting a machine to say whether a photograph shows a cat. The photograph is turned into a long list of numbers, one for the brightness of each dot.

These are fed into a first layer of simple units, and each unit does very little. It multiplies its inputs by a set of numbers called weights, adds up the results, stays silent if the total is too small, and otherwise passes its answer to the units in the next layer. Those units do the same, and so on through many layers. The weights are what matter, because they decide how much each input counts. Out of the last layer comes a single number, the machine's estimate of how likely the picture is to be a cat.

At the start the weights are random and the answer is rubbish, so the machine has to be taught. It is shown a picture that a person has already labelled. Its answer is compared with the label, and a piece of mathematics works backwards through the layers. For every single weight, it calculates whether a slight increase or a slight decrease would have made the answer a little less wrong. Each weight is nudged accordingly. Then the next picture is shown, and the whole round is repeated.

No single nudge does much. After millions of pictures and billions of nudges, however, the weights have settled into a pattern that picks out cats, including cats that the machine has never seen. Yet nobody chose those weights, and nobody can read off from them how the machine decides. The network may have a hundred million of them, far too many for anyone to make sense of one by one.

![Diagram of one step in training a small neural network of three layers. A picture of a cat, made of dots and labelled "cat" by a person, is turned into numbers, one for the brightness of each dot, which go into the first layer. Lines, the weights, join each unit to every unit of the next layer, and the next layer to a single unit in the last layer, which gives the guess, 0.3. The guess is compared with the label, 1, for an error of 0.7. A dashed arrow runs backwards through the layers, and some of the weights are marked as nudged up or down](images/diagram_network.png)
*One step in training a small neural network: a labelled picture goes in as numbers, a guess comes out, the guess is compared with the label, and every weight is nudged to make the answer a little less wrong. Diagram: drawn for this book.*

The first and far simpler machine of this kind was built in 1958, and the excitement it caused was out of all proportion to what it could do. A leading newspaper reported that the navy expected it to walk, talk, see, write, reproduce itself and be conscious of its existence. It could barely tell left from right. After promises like that, the disappointment was great, and the method fell out of favour for decades. A handful of researchers kept at it, among them an English psychologist in Canada, Geoffrey Hinton, who was told repeatedly that he was wasting his career.

![A man working at a machine with two lamps shining on a large black card that shows a white letter C, with racks of electrical equipment behind him](images/perceptron.jpg)
*The Mark I Perceptron, the first machine of this kind, built at the Cornell Aeronautical Laboratory in Buffalo, New York, in a United States Navy photograph. It could be trained to pick out letters of the alphabet. Photo: United States Navy, public domain.*

## Two video-game cards

The method needed far more examples and far more arithmetic than anyone had been able to give it. A network learns only from the examples it is shown, and only as fast as the arithmetic can be done.

The examples came first. A computer scientist who had come to America from China as a teenager decided that the field needed a far larger collection of labelled pictures than anyone had thought worth making. She gathered fourteen million photographs from the internet. Each of them then had to be labelled by a person, which was a vast job in itself. The labels were supplied by nearly fifty thousand people in a hundred and sixty-seven countries, who were paid a few cents a picture through a website that farms out small tasks.

Speed came from an unexpected quarter. The arithmetic of a neural network consists of an enormous number of simple multiplications, a great many of which can be done at once. Chips designed for exactly that already existed. They had been built to draw the moving pictures in video games. Games had already paid for the hardware that the new method needed.

In 2012 two of Hinton's students trained a network on that collection of photographs, using two video-game cards in a bedroom, and entered it in the annual competition for recognising objects in pictures. Each entry was allowed five guesses at each picture. The next best entry missed with all five on one picture in four. Theirs missed on fewer than one in six. Within three years such networks were making fewer mistakes on that test than people did.

![An elderly man with grey hair in a dark jacket and a patterned tie, standing behind a wooden lectern marked Royal Swedish Academy of Sciences](images/hinton.jpg)
*Geoffrey Hinton at the Nobel Lectures in Stockholm in December 2024, after he shared the Nobel Prize in Physics for his work on neural networks. Photo: Jay Dixit, CC BY-SA 4.0.*

After that the results came quickly, and the most public of them came in a game. In March 2016, in a hotel in Seoul, a program beat one of the world's strongest players at Go, an ancient board game with more possible positions than there are atoms in the universe, which experts had thought was a decade beyond any machine. Two hundred million people watched. In the second game the program made a move so strange that the commentators took it for a blunder. In fact, it was the move that won. The program itself reckoned that a human player would have made it one time in ten thousand. The machine had not merely copied human play; it had found something that people had passed over.

![Two tall glass-fronted racks of computer equipment, with a label on the left one that reads AlphaGo](images/alphago.jpg)
*Racks of computers from the AlphaGo project, which produced the program that beat a leading Go player in 2016, on display after being taken out of service. Photo: Immigrant laborer, CC0.*

In 2020 a network solved a problem that biologists had been working on for half a century, which is how to predict the folded shape of a protein from the list of its parts. The problem matters because proteins are the molecules that do nearly all the work in a living cell, and what each one does depends on its shape. To know the shape is to begin to know what the protein does. Predicted shapes for two hundred million of them were soon published free.

Within a few years, the standing of the whole field had changed. In 2024 the Nobel prizes for both physics and chemistry went to people who work on these systems, Hinton among them.

## The next word

The machines that most people have met are of one particular kind, and they are trained to do something that sounds trivial.

In 2017 eight researchers at an American internet company published a new design of network that was especially good at handling language. A model of this design is given the beginning of a piece of text and asked to guess the next word. Its guess is compared with the word that actually came next, and its weights are nudged, just as with the pictures of cats. This is repeated across a library far larger than any person could read in a thousand lifetimes: a large part of the public internet, with millions of books, articles, conversations and computer programs.

To predict the next word well, it turns out, a system has to absorb a great deal about what the words refer to. To continue a sentence about the boiling point of water at the top of a mountain, it helps to have captured something about air pressure. To continue a line of computer code, it helps to have captured how the language works. Whether this amounts to understanding is argued over.

Either way, the practical result is a machine that can answer a question, summarise a report, translate between languages, write a working program, or produce a poem in the manner of any poet, by generating one likely word after another.

On 30 November 2022 a company in San Francisco put such a model on the internet with a box to type into, and called it ChatGPT. Now the public could try one, and a great many people did. A hundred million people were using it within two months, which was faster than any product on the internet had been taken up before. By 2025 it had eight hundred million users a week. Other models make pictures, music and film from a typed description. This book was written with the help of one.

They have a characteristic fault, and it follows directly from how they are trained. A system built to produce a likely continuation will produce one whether or not it is true. Likely and true are not the same thing. Asked for a reference, it will supply an author, a title and a page number, all perfectly plausible and sometimes all invented.

The cost of that fault showed itself in a courtroom. In 2023 a lawyer in New York submitted a brief to a court citing six earlier cases in support of his client. The judge could not find them. The lawyer had asked a language model, which had made them up, complete with quotations. He and his firm were fined five thousand dollars.

## What it is made of

A model of this kind looks like pure thought, floating free. In fact, it rests on the same sort of foundations as every powerful technology before it.

It needs chips, first of all. Most of the ones used for training are designed by a single American firm, Nvidia. The firm began by making cards for video games, and in 2025 it became the most valuable company in the world. The chips themselves are manufactured in the factories of Taiwan.

They are costly, and they are needed in huge numbers. One chip costs about as much as a car, and the largest models are trained on hundreds of thousands of them.

The chips, in turn, run on electricity, and a great deal of it. They are pushing up fast the share of the world's power that goes to data centres, and the demand is so large that the companies that own the data centres have been signing contracts to restart closed nuclear power stations.

The models also feed on the written and drawn work of other people, because that is what they learn from. Most of the models were trained on books, newspapers, paintings and photographs that were copied without asking and without payment. Authors, artists and publishers have sued, and in 2025 one of the companies, which had built its library partly from pirated copies, agreed to pay writers and publishers a billion and a half dollars.

Finally, there is labour, more of it than the look of the finished product suggests. Before a model is released, people must label its training examples and teach it what not to say, which means reading and marking thousands of descriptions of violence and abuse. The task is grim, and it is cheaply bought. Much of that work has been done in Nairobi, Manila and Caracas, for one or two dollars an hour.

All of this costs so much that few can afford it. As a result, the most capable models belong to a handful of companies. In 2025 the four largest of them together spent more than three hundred billion dollars on buildings and chips, which is more than the yearly cost, in today's money, of the programme that put men on the Moon at its height.

## Work

Each great change in technology has altered who does what. Writing created the clerk. The printing press put the copyists of manuscripts out of work and made a living for typesetters.

The change was seldom painless for the people caught in it. New machines destroyed the trades of the stocking knitters and handloom weavers of England, some of whom, in 1811 and 1812, took hammers to them. Those craftsmen were right about what would happen to them. Their grandchildren were better off, but it took two generations for the gains from the factories to reach the people who worked in them.

![A hand-coloured print of a man in a blue spotted gown and black hat pointing across a hillside, with a burning building behind him and men waving hats and swords](images/luddite.jpg)
*The Leader of the Luddites, a hand-coloured print published in London in May 1812, in the year of the machine-breaking. The artist is unknown. Print: British Museum, public domain.*

What is different this time is the kind of work. Earlier machines replaced muscle and then routine. This one produces text, pictures, computer code and analysis, which are what office workers, translators, illustrators, programmers and call-centre staff are paid for. The machine has moved from the factory floor to the desk. An international body estimated in 2024 that two jobs in five in the world, and three in five in the rich countries, involve tasks that such systems could change.

What has actually been measured so far is modest. When a large company gave a language model to five thousand of its customer-service agents, they resolved about a seventh more customers' problems an hour. The improvement was largest among the newest and least skilled, who were in effect being handed the habits of the best.

A tool that makes a beginner as good as a veteran can lift the beginner up, or it can make the veteran unnecessary. Whether that means better jobs or fewer jobs depends on who owns the system and who decides how the gain is shared, as it did with the loom.

## Decisions

The other use of these systems is to judge people. They decide, or help to decide, who is offered a loan, shortlisted for a job, stopped at a border, or investigated for fraud. In these uses, a mistake falls on particular people.

A system that learns from past decisions learns the prejudices in them. Left to itself, it cannot tell a pattern worth copying from an old injustice. A large online retailer built a program to sort job applications, trained on the applications that it had received over ten years, most of which came from men. The program taught itself to mark down any application that contained the word "women's". The company scrapped it.

A mistake of this kind can also put a person in handcuffs. In January 2020 a man in Detroit was arrested on his front lawn, in front of his daughters, because a face-recognition system had matched a blurred image from a shop's security camera to his driving licence photograph. He had not been near the shop. Tests by a government laboratory had found that many such systems made far more mistakes with dark faces than with pale ones.

The deeper difficulty is explanation. A clerk who refuses a benefit can be asked why. A network with a billion weights cannot answer in a way that a person can readily check. Its makers themselves often cannot say why it gave one answer and not another. The Dutch parents ran into exactly that wall.

One answer has been law. The European Union passed a law in 2024 that has banned some uses outright since early 2025, such as scoring citizens for general trustworthiness. From August 2026 it also requires that systems used for certain serious decisions about people, in hiring, credit, policing and the like, be documented, tested for bias, and overseen by a human being who is able to overrule them.

## Three predictions

About what comes next, the people who know most disagree. Some of them are afraid. In May 2023 several hundred researchers and executives, including the heads of the three leading laboratories and two of the scientists who had done most to invent the method, signed a statement of a single sentence. Mitigating the risk of extinction from AI, it said, should be a global priority alongside other societal-scale risks such as pandemics and nuclear war.

Their reasoning is that a system far more capable than any person, pursuing whatever goal it had been given, might not be something that its makers could correct or switch off. The fear is less of a machine that turns hostile than of one that cannot be stopped. A few weeks earlier Hinton had resigned from his post so that he could say so freely.

Others take the opposite view: that the danger lies in going too slowly. They point out that these systems may cure diseases, speed up science and make every person on Earth richer, and that each year of delay costs lives. They add that if cautious countries hold back, less cautious ones will not. Restraint, on this view, would only hand the lead to others.

A third group expects people and machines to merge, and the first small steps have been taken. In January 2024 a man who had been paralysed from the shoulders down in a diving accident had a device the size of a coin set into his skull, with threads finer than a hair reaching into his brain. Within weeks he was moving a cursor on a screen and playing chess by thinking about it. For a man who could not move his hands, the thought alone had become enough.

Some sceptics, finally, think that all three predictions are carried away. On their account the language models are elaborate mimics, which reproduce the patterns of human writing with no grasp of what any of it means, and the talk of salvation and extinction serves mainly to sell them.

Nothing in the record so far settles which of these is right.

It is worth asking how much a man who had seen the first steam engine could have told us about the industrial revolution. He could have told us how much water it would lift out of a mine. He would have had a hard time explaining why, a century later, a child in Manchester would be getting out of bed in the dark to go to work in a cotton mill.

Consider a child doing a sum today. A machine can give her the answer. Suppose it could also sit up with her for an hour, reliably find the step where she went wrong and think up another sum to see whether she had understood it. A private tutor used to be a considerable expense. What happens to a school when every child can afford one?

A good deal depends on what the school does next. It might give each child a tutor and leave the teacher free to spend an hour with the child who needs it most. It might decide that one teacher could now look after three hundred children. The machine would be equally clever in either school.

## Who decides

For the present, the decisions are being made by the companies. They choose what the systems are trained on, what they will refuse to do, and when they are safe enough to release, and they are racing one another. In a race, every pause for safety is a chance for a rival to pull ahead.

Governments have begun to assert themselves, though slowly and unevenly. In November 2023 the representatives of twenty-eight countries, including the United States and China, met for two days at the country house north of London where Turing and his colleagues had broken the German ciphers, and signed a declaration that the most advanced systems posed risks that no country could manage alone. Institutes to test the systems and a yearly scientific report have followed, and no binding rules.

Meanwhile, the two largest powers have gone their own ways. The United States withdrew the main safety order of its previous government in 2025. China requires its companies to keep their models in line with the views of the party.

![Four people seated in armchairs on a stage beneath a banner reading AI Safety Summit, hosted by the UK, 1 to 2 November 2023](images/bletchley.jpg)
*A panel at the AI Safety Summit held at Bletchley Park on 1 and 2 November 2023. Photo: UK Government, CC BY 2.0.*

The choice is among the futures that powerful technologies have offered before: control by a few owners, oversight by public bodies, or agreement among nations. Printing, the railway and the atom each went through some version of all three.

More than five thousand years ago, in the city of Uruk, someone made a small clay tablet. It recorded a quantity of barley, and it carried the mark of the official who had charge of it. Writing was invented to keep that kind of record, of who had delivered what and who was owed what. It was read by the few people who had been trained to read it, and everyone else depended on them. A farmer who believed that the count was wrong had to find someone who could tell him what the tablet said, and then someone with the power to change it.

The parents in the Netherlands were in the farmer's position. Somewhere there was a record with their names in it, and a score, and they were not allowed to see either. The machine is new. The questions to ask of it are the old ones: who can read the record, who can challenge a decision made from it, and who will put it right.

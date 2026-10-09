## plot mixture of three items using R package Ternary
require(Ternary)
## a function for the purpose
## (for "quick and dirty" only, 
##  no fine-tuning of label positions etc)
myTernary <- function(dat, pick, 
                      pch=16, main="", 
                      ...){
  ## ... holds further arguments for TernaryPoints
  ## sanity checks
  stopifnot(length(pick)==3)
  stopifnot(length(unique(pick))==3)
  stopifnot(all(pick %in% 1:ncol(dat)))
  ## extract variable names
  vn <- names(dat)[pick]
  ## create a canvas for the data points
  TernaryPlot(axis.labels=FALSE, 
              axis.tick=FALSE, 
              atip=vn[1], 
              btip=vn[2], 
              ctip=paste(vn[3]), 
              atip.rotate=0, atip.pos=3,
              btip.rotate = 0, btip.pos=1,
              ctip.rotate = 0, ctip.pos=1,
              grid.lines = 4, xpd=NA,
              main=main)
  TernaryPoints(dat[,vn], pch=pch, ...)
}

## reading the data
## which are stored in the working directory
## (inspect with getwd())
datInterests <- read.csv("Focus of your interests_.csv")
datCompetencies <- read.csv("Your relative competencies.csv")
datRPythonCompetencies <- read.csv("Your relative R  Python  Other-none skills.csv")
summary(datRPythonCompetencies)
## there are many NA values
## they seem to represent zeroes
## NA values are not permitted for ternary plots
datRPythonCompetencies$R[which(is.na(datRPythonCompetencies$R))] <- 0
datRPythonCompetencies$Python[which(is.na(datRPythonCompetencies$Python))] <- 0
datRPythonCompetencies$Other.None[which(is.na(datRPythonCompetencies$Other.None))] <- 0

cairo_pdf(filename = "Triangles2026.pdf")
par(mar=c(4,2,2,4)+0.1)
myTernary(datInterests, 4:2, pch=1, 
          lwd=2,
          main="Focus of your interests")
myTernary(datCompetencies, 2:4, pch=1, 
          lwd=2,
          main="Your relative competencies")
myTernary(datRPythonCompetencies, 2:4, pch=1, 
          lwd=2,
          main="Your relative R Python competencies")
dev.off()

### code from the lecture
# TernaryPlot(axis.labels=FALSE, axis.tick=FALSE, 
#             atip="                 Job", btip="Math/Stats", ctip="Compute", 
#             atip.rotate=0, atip.pos=3,
#             grid.lines = 4)
# ## if the data come in different order, they have to be 
# ## arranged in this order for the plot to be correct
#  # TernaryText(rbind(90,5,5), "Job")
#  # TernaryText(rbind(5,90,5), "Math/Stats")
#  # TernaryText(rbind(5,5,90), "Compute")
# ## courseData
# ## first column = top corner
# ## second column = bottom right corner
# ## third column = bottom left corner
# dat <- read.csv("Focus of your interests_.csv")
# TernaryPoints(dat[,c(4,3,2)], pch=16)

